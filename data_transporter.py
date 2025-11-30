# 数据传输类（面向对象封装，Socket原生实现，无框架）
import socket
import json

class DataTransporter:
    def __init__(self, host="127.0.0.1", port=8888):
        """初始化传输地址、端口（本地Socket通信）"""
        self.host = host  # 传输主机（本地）
        self.port = port  # 传输端口

    def pack_data(self, data):
        """打包数据（JSON格式，便于传输）"""
        return json.dumps(data).encode("utf-8")

    def send_data(self, data):
        """发送数据（采集端→存储端）"""
        # 建立Socket连接（TCP）
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((self.host, self.port))
            packed_data = self.pack_data(data)
            s.sendall(packed_data)
            print(f"数据传输成功：{data}")

    def receive_data(self):
        """接收数据（存储端接收采集端数据）"""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.host, self.port))
            s.listen(5)
            conn, addr = s.accept()
            with conn:
                print(f"连接成功：{addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    # 解析数据
                    unpacked_data = json.loads(data.decode("utf-8"))
                    print(f"接收数据成功：{unpacked_data}")
                    return unpacked_data