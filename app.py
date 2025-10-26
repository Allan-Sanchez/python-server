from flask import Flask, render_template, jsonify
import psutil
import platform
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    """Página principal con el dashboard de monitoreo"""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """Endpoint API que retorna las estadísticas del sistema"""
    try:
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        cpu_freq = psutil.cpu_freq()

        # Memoria
        memory = psutil.virtual_memory()

        # Disco
        disk = psutil.disk_usage('/')

        # Red
        net_io = psutil.net_io_counters()

        # Procesos
        process_count = len(psutil.pids())

        # Información del sistema
        boot_time = datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")

        stats = {
            'cpu': {
                'percent': cpu_percent,
                'count': cpu_count,
                'frequency': {
                    'current': round(cpu_freq.current, 2) if cpu_freq else 0,
                    'min': round(cpu_freq.min, 2) if cpu_freq else 0,
                    'max': round(cpu_freq.max, 2) if cpu_freq else 0
                }
            },
            'memory': {
                'total': round(memory.total / (1024**3), 2),  # GB
                'available': round(memory.available / (1024**3), 2),  # GB
                'used': round(memory.used / (1024**3), 2),  # GB
                'percent': memory.percent
            },
            'disk': {
                'total': round(disk.total / (1024**3), 2),  # GB
                'used': round(disk.used / (1024**3), 2),  # GB
                'free': round(disk.free / (1024**3), 2),  # GB
                'percent': disk.percent
            },
            'network': {
                'bytes_sent': round(net_io.bytes_sent / (1024**2), 2),  # MB
                'bytes_recv': round(net_io.bytes_recv / (1024**2), 2),  # MB
                'packets_sent': net_io.packets_sent,
                'packets_recv': net_io.packets_recv
            },
            'system': {
                'platform': platform.system(),
                'platform_release': platform.release(),
                'platform_version': platform.version(),
                'architecture': platform.machine(),
                'processor': platform.processor(),
                'boot_time': boot_time,
                'process_count': process_count
            }
        }

        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Servidor de monitoreo iniciado en http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
