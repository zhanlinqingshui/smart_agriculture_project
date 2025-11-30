# 项目主程序（整合采集、传输、存储功能，无框架）
from data_collector import DataCollector  
from data_transporter import DataTransporter  
from data_storer import DataStorer
import time

if __name__ == "__main__":  
    # 1. 初始化三大模块
    collector = DataCollector()  # 采集模块
    transporter = DataTransporter()  # 传输模块
    storer = DataStorer()  # 存储模块

    # 2. 循环执行：采集→传输→存储（模拟实时运行）
    while True:
        # 步骤1：采集数据
        print("\n【步骤1：数据采集】")
        collected_data = collector.collect_data()  
        print(f"采集到有效数据：{collected_data}")

        # 步骤2：传输数据（采集端发送→存储端接收）
        print("【步骤2：数据传输】")
        # 启动存储端接收数据（多线程模拟，避免阻塞）
        import threading
        receive_thread = threading.Thread(target=transporter.receive_data)
        receive_thread.start()  
        time.sleep(1)
        # 发送数据
        transporter.send_data(collected_data)
        receive_thread.join()

        # 步骤3：存储数据（将接收的数据写入JSON文件）
        print("【步骤3：数据存储】")
        storer.store_data(collected_data)

        # 定时采集（每30秒1次，符合需求文档）
        print("等待30秒后进行下一次采集...")
        time.sleep(30)