# 数据存储类（无pymysql依赖，JSON文件存储，面向对象封装，无框架）
import json
import os
from datetime import datetime

class DataStorer:
    def __init__(self, store_path="environment_data.json"):
        """初始化存储路径（本地JSON文件，无需数据库）"""
        self.store_path = store_path  # 存储文件名称，默认在项目根目录
        # 初始化JSON文件（若文件不存在，创建空文件并写入初始格式）
        if not os.path.exists(self.store_path):
            with open(self.store_path, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False, indent=2)

    def read_data(self):
        """读取本地JSON文件中的数据（模拟数据库查询）"""
        with open(self.store_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def store_data(self, data):
        """核心存储方法：将接收的有效数据写入本地JSON文件（替代数据库）"""
        try:
            # 读取已有数据
            existing_data = self.read_data()
            # 新增当前采集的数据（保留所有历史数据，模拟数据库插入）
            existing_data.extend(data)
            # 写入JSON文件（格式化存储，便于查看）
            with open(self.store_path, "w", encoding="utf-8") as f:
                json.dump(existing_data, f, ensure_ascii=False, indent=2)
            
            # 模拟数据流转日志存储（写入单独日志文件，贴合原设计）
            log_data = {
                "flow_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "flow_step": "store",
                "flow_status": "success",
                "store_count": len(data),
                "message": f"{len(data)}条环境数据存储成功"
            }
            with open("data_flow_log.json", "a", encoding="utf-8") as f:
                json.dump(log_data, f, ensure_ascii=False, indent=2)
                f.write("\n")  # 换行分隔，便于查看
            
            print(f"{len(data)}条数据存储成功（存储路径：{self.store_path}）")
            print("数据流转日志已记录（日志文件：data_flow_log.json）")
        
        except Exception as e:
            print(f"数据存储失败：{str(e)}")

    def query_data(self, data_type=None, start_time=None):
        """模拟数据库查询功能（贴合课程SQL重点，保留查询逻辑）"""
        existing_data = self.read_data()
        # 按数据类型查询（如查询温度数据）
        if data_type:
            existing_data = [item for item in existing_data if item["data_type"] == data_type]
        # 按采集时间查询（模拟SQL时间范围查询）
        if start_time:
            existing_data = [item for item in existing_data if item["collect_time"] >= start_time]
        return existing_data