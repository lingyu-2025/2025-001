#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Python script to read logs from Alibaba Cloud SLS (Service Log Service)
"""

import os
import time


def read_sls_logs_alternative():
    """
    Alternative approach using aliyun-log-python-sdk (more direct SLS SDK)
    """
    try:
        from aliyun.log import LogClient
        
        # Configuration - You need to replace these with your actual values
        endpoint = os.getenv('SLS_ENDPOINT', 'cn-hangzhou.sls.aliyuncs.com')  # Your endpoint
        access_key_id = os.getenv('ALIBABA_ACCESS_KEY_ID', 'YOUR_ACCESS_KEY_ID')
        access_key_secret = os.getenv('ALIBABA_ACCESS_KEY_SECRET', 'YOUR_ACCESS_KEY_SECRET')
        project_name = os.getenv('SLS_PROJECT_NAME', 'your-project-name')
        logstore_name = os.getenv('SLS_LOGSTORE_NAME', 'your-logstore-name')
        
        # Create log client
        client = LogClient(endpoint, access_key_id, access_key_secret)
        
        # Get logs
        from_time = int(time.time()) - 3600  # Last hour
        to_time = int(time.time())  # Current time
        query = "*"  # Query string, "*" means all logs
        
        response = client.get_log(project_name, logstore_name, from_time, to_time, query=query, size=100)
        
        # Print logs
        print("SLS Logs (Alternative Method):")
        for log in response.get_logs():
            print(f"Time: {log.timestamp}, Content: {log.contents}")
            
    except ImportError:
        print("aliyun-log-python-sdk is not installed. Install it using: pip install aliyun-log-python-sdk")
    except Exception as e:
        print(f"Error reading SLS logs: {e}")


if __name__ == "__main__":
    import time
    
    print("Reading SLS logs...")
    print("Make sure you have set the required environment variables or updated the default values in the script.")
    print("\nTo use this script, you need to:")
    print("1. Install required packages: pip install aliyun-python-sdk-sls aliyun-log-python-sdk")
    print("2. Set environment variables for your Alibaba Cloud credentials")
    print("3. Update the project and logstore names")
    
    # Run the first method (commented out as it requires specific SLS SDK)
    # read_sls_logs()
    
    # Run the alternative method
    read_sls_logs_alternative()