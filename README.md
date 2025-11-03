# 2025-001

# SLS Log Reader

This Python script demonstrates how to read logs from Alibaba Cloud SLS (Service Log Service).

## Prerequisites

- Python 3.x
- Alibaba Cloud account with SLS service configured
- Access Key ID and Access Key Secret with appropriate permissions

## Installation

Install the required packages:

```bash
pip install aliyun-log-python-sdk
```

## Configuration

You need to set the following environment variables or update the default values in the script:

- `SLS_ENDPOINT`: Your SLS endpoint (e.g., `cn-hangzhou.sls.aliyuncs.com`)
- `ALIBABA_ACCESS_KEY_ID`: Your Alibaba Cloud Access Key ID
- `ALIBABA_ACCESS_KEY_SECRET`: Your Alibaba Cloud Access Key Secret
- `SLS_PROJECT_NAME`: Your SLS project name
- `SLS_LOGSTORE_NAME`: Your SLS logstore name

## Usage

```bash
# Set environment variables
export SLS_ENDPOINT="your-endpoint.sls.aliyuncs.com"
export ALIBABA_ACCESS_KEY_ID="your-access-key-id"
export ALIBABA_ACCESS_KEY_SECRET="your-access-key-secret"
export SLS_PROJECT_NAME="your-project-name"
export SLS_LOGSTORE_NAME="your-logstore-name"

# Run the script
python read_sls_logs.py
```

Or run directly with environment variables:

```bash
SLS_ENDPOINT="your-endpoint.sls.aliyuncs.com" \
ALIBABA_ACCESS_KEY_ID="your-access-key-id" \
ALIBABA_ACCESS_KEY_SECRET="your-access-key-secret" \
SLS_PROJECT_NAME="your-project-name" \
SLS_LOGSTORE_NAME="your-logstore-name" \
python read_sls_logs.py
```

## Script Features

- Connects to Alibaba Cloud SLS using provided credentials
- Retrieves logs from the specified project and logstore
- Allows custom query strings for filtering logs
- Includes error handling for common issues

## Notes

- Make sure your Access Key has the necessary permissions to read from the specified SLS project and logstore
- The script retrieves logs from the last hour by default, but this can be modified
- The script limits results to 100 log entries by default, but this can be modified