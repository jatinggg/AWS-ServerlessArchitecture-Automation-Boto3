import boto3
import datetime

def lambda_handler(event, context):
    bucket_name = 'jatin-processed-2108'  
    days_threshold = 30

    s3 = boto3.client('s3')
    deleted_files = []
   
    cutoff_date = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days_threshold)  #cutoff date

    response = s3.list_objects_v2(Bucket=bucket_name)  # List objects in the bucket

    if 'Contents' in response:
        for obj in response['Contents']:
            if obj['LastModified'] < cutoff_date:
                s3.delete_object(Bucket=bucket_name, Key=obj['Key'])
                deleted_files.append(obj['Key'])

    # Logging
    if deleted_files:
        print("Deleted files:")
        for file in deleted_files:
            print(file)
    else:
        print("No files older than 30 days found.")
