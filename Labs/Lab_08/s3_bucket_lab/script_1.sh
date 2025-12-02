#!/usr/bin/env bash

LOCAL_FILE="$1"
BUCKET_NAME="$2"
EXPIRES_IN="$3"

aws s3 cp "$LOCAL_FILE" "s3://$BUCKET_NAME/"

aws s3 presign --expires-in $EXPIRES_IN s3://$BUCKET_NAME/$LOCAL_FILE

