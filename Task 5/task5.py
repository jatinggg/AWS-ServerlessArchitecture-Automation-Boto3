import boto3
from datetime import datetime

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')

    # Extract instance ID from the event
    try:
        instance_id = event['detail']['instance-id']
    except KeyError:
        print("Instance ID not found in event payload.")
        return {
            'statusCode': 400,
            'body': 'Invalid event structure.'
        }

    # Prepare tags
    current_date = datetime.utcnow().strftime('%Y-%m-%d')
    tags = [
        {'Key': 'LaunchDate', 'Value': current_date},
        {'Key': 'Owner', 'Value': 'Jatin-AutoTagged'}
    ]

    # Apply tags to the instance
    try:
        ec2.create_tags(Resources=[instance_id], Tags=tags)
        print(f"Successfully tagged instance {instance_id} with: {tags}")
        return {
            'statusCode': 200,
            'body': f"Tagged instance {instance_id}"
        }
    except Exception as e:
        print(f"Error tagging instance {instance_id}: {str(e)}")
        return {
            'statusCode': 500,
            'body': f"Failed to tag instance {instance_id}"
        }
