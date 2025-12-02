#!/usr/bin/env python3

import sys
import boto3
import requests
import os


file_url = sys.argv[1]
bucket_name = sys.argv[2]
expires_in = int(sys.argv[3])
local_file_name = file_url.split("/")[-1]

response = requests.get(file_url)


with open(file_name, "wb") as data:
    data.write(response.content)

s3_key = local_file_name
s3 = boto3.client('s3', region_name="us-east-1")
s3.upload_file(
    Filename=local_file_name,
    Bucket=bucket_name,
    Key=s3_key
)
presigned_url = s3.generate_presigned_url(
    "get_object",
    Params={"Bucket": bucket_name, "Key": file_name},
    ExpiresIn=expires_in
)

print(presigned_url)
