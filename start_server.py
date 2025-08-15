#!/usr/bin/env python3
"""
Jelly的AI果酱罐 - 本地服务器启动脚本
用于避免CORS问题，确保API请求正常工作
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

def main():
    # 设置服务器参数
    PORT = 8080
    HOST = 'localhost'
    
    # 尝试寻找可用端口
    def find_free_port(start_port=8080, max_port=8090):
        import socket
        for port in range(start_port, max_port + 1):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind((HOST, port))
                    return port
            except OSError:
                continue
        return None
    
    # 寻找可用端口
    available_port = find_free_port()
    if available_port:
        PORT = available_port
    else:
        print("❌ 无法找到可用端口 (8080-8090)")
        print("请手动关闭占用端口的程序，或修改 PORT 变量")
        sys.exit(1)
    
    # 切换到当前目录
    os.chdir(Path(__file__).parent)
    
    # 创建HTTP服务器
    handler = http.server.SimpleHTTPRequestHandler
    
    # 设置CORS头
    class CORSRequestHandler(handler):
        def end_headers(self):
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
            super().end_headers()
    
    try:
        with socketserver.TCPServer((HOST, PORT), CORSRequestHandler) as httpd:
            server_url = f"http://{HOST}:{PORT}"
            
            print("=" * 60)
            print("🎙️  Jelly的AI果酱罐 - AI广播编辑器")
            print("=" * 60)
            print(f"🚀 服务器启动成功！")
            print(f"📡 服务器地址: {server_url}")
            print(f"📂 服务目录: {os.getcwd()}")
            print("=" * 60)
            print("💡 使用说明：")
            print("   1. 浏览器将自动打开应用页面")
            print("   2. 如未自动打开，请手动访问上述地址")
            print("   3. 按 Ctrl+C 停止服务器")
            print("=" * 60)
            
            # 自动打开浏览器
            try:
                webbrowser.open(server_url)
                print("🌐 浏览器正在打开...")
            except Exception as e:
                print(f"⚠️  无法自动打开浏览器: {e}")
                print(f"请手动打开浏览器并访问: {server_url}")
            
            print("\n🎵 服务器运行中，等待连接...")
            print("   (按 Ctrl+C 停止服务器)\n")
            
            # 启动服务器
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n🛑 服务器已停止")
        print("感谢使用 Jelly的AI果酱罐！")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ 端口 {PORT} 已被占用")
            print("请关闭其他占用该端口的程序，或修改 PORT 变量")
        else:
            print(f"❌ 服务器启动失败: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
