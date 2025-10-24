import boto3
import json
import logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)
sns = boto3.client('sns')
SNS_TOPIC_ARN = 'arn:aws:sns:eu-west-2:975050024946:Jatin-Dynamo-Alerts' 

def lambda_handler(event, context):
    for record in event.get('Records', []):
        if record.get('eventName') == 'MODIFY':
            old_image = record['dynamodb'].get('OldImage', {})
            new_image = record['dynamodb'].get('NewImage', {})
            alert_message = { # Format the change alert
                'Table': 'Jatin-DynamoDB-Table',
                'ChangeType': 'MODIFY',
                'OldItem': {k: list(v.values())[0] for k, v in old_image.items()},
                'NewItem': {k: list(v.values())[0] for k, v in new_image.items()}
            }
            logger.info(f"Detected item update: {json.dumps(alert_message)}")

            try:             # Send SNS notification
                response=sns.publish(TopicArn=SNS_TOPIC_ARN,Subject='DynamoDB Item Updated',Message=json.dumps(alert_message,indent=2))
                logger.info(f"SNS notification sent: {response}")
            except Exception as e:
                logger.error(f"Failed to send SNS alert: {str(e)}")

    return {
        'statusCode': 200,
        'body': json.dumps('Stream event processed.')
    }
