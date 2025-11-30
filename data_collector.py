# 数据采集类（面向对象封装，无框架）
import time
import random

class DataCollector:
    def __init__(self, device_id="DEVICE_001"):
        """初始化采集设备ID、采集数据类型"""
        self.device_id = device_id  # 采集设备编号
        self.data_types = ["temp", "hum", "light", "soil"]  # 数据类型
        self.valid_ranges = {  # 数据合法性校验范围
            "temp": (0, 50),
            "hum": (0, 100),
            "light": (0, 10000),
            "soil": (0, 100)
        }

    def simulate_data(self, data_type):
        """模拟读取环境数据（替代模拟软件，实际可对接真实模拟工具）"""
        min_val, max_val = self.valid_ranges[data_type]
        if data_type == "temp":
            return round(random.uniform(min_val, max_val), 2)
        elif data_type == "hum":
            return round(random.uniform(min_val, max_val), 2)
        elif data_type == "light":
            return round(random.uniform(min_val, max_val), 0)
        elif data_type == "soil":
            return round(random.uniform(min_val, max_val), 2)

    def validate_data(self, data_type, data_value):
        """数据合法性校验（符合需求文档要求）"""
        min_val, max_val = self.valid_ranges[data_type]
        return min_val <= data_value <= max_val

    def collect_data(self):
        """核心采集方法：采集所有类型数据，校验后返回"""
        collected_data = []
        collect_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        for data_type in self.data_types:
            data_value = self.simulate_data(data_type)
            data_status = 1 if self.validate_data(data_type, data_value) else 0
            collected_data.append({
                "device_id": self.device_id,
                "data_type": data_type,
                "data_value": data_value,
                "collect_time": collect_time,
                "data_status": data_status
            })
        # 过滤异常数据，仅返回有效数据
        return [data for data in collected_data if data["data_status"] == 1]