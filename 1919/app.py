from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
from datetime import datetime
import uuid
import requests

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here-change-in-production')

# مجلد لحفظ البيانات
DATA_DIR = 'data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_link():
    # توليد رابط فريد
    link_id = str(uuid.uuid4())[:8]
    link_data = {
        'id': link_id,
        'created_at': datetime.now().isoformat(),
        'visits': []
    }
    
    # حفظ البيانات
    with open(os.path.join(DATA_DIR, f'{link_id}.json'), 'w', encoding='utf-8') as f:
        json.dump(link_data, f, ensure_ascii=False, indent=2)
    
    link_url = request.host_url + f'track/{link_id}'
    return jsonify({'success': True, 'link': link_url, 'id': link_id})

@app.route('/track/<link_id>')
def track(link_id):
    try:
        from user_agents import parse
    except ImportError:
        parse = None
    
    # الحصول على معلومات الزائر
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if ',' in ip:
        ip = ip.split(',')[0].strip()
    
    user_agent_str = request.headers.get('User-Agent', 'Unknown')
    referer = request.headers.get('Referer', 'Unknown')
    accept_language = request.headers.get('Accept-Language', 'Unknown')
    
    # تحليل User-Agent
    try:
        if parse:
            ua = parse(user_agent_str)
            browser = f"{ua.browser.family} {ua.browser.version_string}" if ua.browser else 'Unknown'
            os_info = f"{ua.os.family} {ua.os.version_string}" if ua.os else 'Unknown'
            device = ua.device.family if ua.device else 'Unknown'
            is_mobile = ua.is_mobile
            is_tablet = ua.is_tablet
            is_pc = ua.is_pc
        else:
            browser = 'Unknown'
            os_info = 'Unknown'
            device = 'Unknown'
            is_mobile = False
            is_tablet = False
            is_pc = True
    except:
        browser = 'Unknown'
        os_info = 'Unknown'
        device = 'Unknown'
        is_mobile = False
        is_tablet = False
        is_pc = True
    
    # محاولة الحصول على الموقع الجغرافي
    try:
        geo_response = requests.get(f'http://ip-api.com/json/{ip}?fields=status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,query', timeout=10)
        geo_data = geo_response.json()
        
        # تحديد ما إذا كان الـ IP خاص/محلي
        def is_private_ip(addr: str) -> bool:
            try:
                if addr.startswith('10.') or addr.startswith('192.168.') or addr.startswith('127.'):
                    return True
                if addr.startswith('172.'):
                    parts = addr.split('.')
                    if len(parts) >= 2 and parts[1].isdigit():
                        second = int(parts[1])
                        return 16 <= second <= 31
                if addr in ('::1', '::', '0:0:0:0:0:0:0:1'):
                    return True
            except Exception:
                pass
            return False

        is_private = is_private_ip(ip or '')

        # التأكد من وجود الإحداثيات
        lat = geo_data.get('lat', 0) if geo_data.get('status') == 'success' else 0
        lon = geo_data.get('lon', 0) if geo_data.get('status') == 'success' else 0
        
        # إذا لم تكن الإحداثيات متوفرة، جرب APIs أخرى
        if not lat or not lon or lat == 0 or lon == 0:
            try:
                alt_response = requests.get(f'https://ipapi.co/{ip}/json/', timeout=10)
                alt_data = alt_response.json()
                if not alt_data.get('error') and alt_data.get('latitude') and alt_data.get('longitude'):
                    lat = alt_data.get('latitude')
                    lon = alt_data.get('longitude')
            except:
                pass
        
        # API ثالث
        if (not lat or not lon or lat == 0 or lon == 0):
            try:
                alt2_response = requests.get(f'https://ip-api.io/json/{ip}', timeout=10)
                alt2_data = alt2_response.json()
                if alt2_data.get('latitude') and alt2_data.get('longitude'):
                    lat = alt2_data.get('latitude')
                    lon = alt2_data.get('longitude')
            except:
                pass
        
        location_info = {
            'ip': ip,
            'country': geo_data.get('country', 'Unknown'),
            'country_code': geo_data.get('countryCode', 'Unknown'),
            'region': geo_data.get('regionName', 'Unknown'),
            'city': geo_data.get('city', 'Unknown'),
            'zip': geo_data.get('zip', 'Unknown'),
            'lat': float(lat) if lat else 0,
            'lon': float(lon) if lon else 0,
            'timezone': geo_data.get('timezone', 'Unknown'),
            'isp': geo_data.get('isp', 'Unknown'),
            'org': geo_data.get('org', 'Unknown'),
            'as': geo_data.get('as', 'Unknown'),
            'user_agent': user_agent_str,
            'browser': browser,
            'os': os_info,
            'device': device,
            'is_mobile': is_mobile,
            'is_tablet': is_tablet,
            'is_pc': is_pc,
            'referer': referer,
            'language': accept_language.split(',')[0] if accept_language != 'Unknown' else 'Unknown',
            'screen_width': request.headers.get('X-Screen-Width', 'Unknown'),
            'screen_height': request.headers.get('X-Screen-Height', 'Unknown'),
            'timestamp': datetime.now().isoformat(),
            'is_private_ip': is_private
        }
    except Exception as e:
        location_info = {
            'ip': ip,
            'country': 'Unknown',
            'country_code': 'Unknown',
            'region': 'Unknown',
            'city': 'Unknown',
            'zip': 'Unknown',
            'lat': 0,
            'lon': 0,
            'timezone': 'Unknown',
            'isp': 'Unknown',
            'org': 'Unknown',
            'as': 'Unknown',
            'user_agent': user_agent_str,
            'browser': browser,
            'os': os_info,
            'device': device,
            'is_mobile': is_mobile,
            'is_tablet': is_tablet,
            'is_pc': is_pc,
            'referer': referer,
            'language': accept_language.split(',')[0] if accept_language != 'Unknown' else 'Unknown',
            'screen_width': 'Unknown',
            'screen_height': 'Unknown',
            'timestamp': datetime.now().isoformat(),
            'is_private_ip': False
        }
    
    # حفظ الزيارة
    file_path = os.path.join(DATA_DIR, f'{link_id}.json')
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            link_data = json.load(f)
        
        link_data['visits'].append(location_info)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(link_data, f, ensure_ascii=False, indent=2)
    
    # عرض صفحة تحميل بسيطة
    return render_template('track.html', link_id=link_id)

@app.route('/results/<link_id>')
def results(link_id):
    file_path = os.path.join(DATA_DIR, f'{link_id}.json')
    if not os.path.exists(file_path):
        return render_template('error.html', message='الرابط غير موجود')
    
    with open(file_path, 'r', encoding='utf-8') as f:
        link_data = json.load(f)
    
    return render_template('results.html', link_data=link_data, link_id=link_id)

@app.route('/api/results/<link_id>')
def api_results(link_id):
    file_path = os.path.join(DATA_DIR, f'{link_id}.json')
    if not os.path.exists(file_path):
        return jsonify({'error': 'الرابط غير موجود'}), 404
    
    with open(file_path, 'r', encoding='utf-8') as f:
        link_data = json.load(f)
    
    return jsonify(link_data)

if __name__ == '__main__':
    # For production server, set debug=False
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
