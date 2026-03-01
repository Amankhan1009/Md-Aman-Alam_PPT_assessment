import json
import boto3

sns = boto3.client('sns')

SNS_TOPIC_ARN = "YOUR_SNS_TOPIC_ARN"

def lambda_handler(event, context):

    bucket_name = event['Records'][0]['s3']['bucket']['name']
    file_name = event['Records'][0]['s3']['object']['key']

    message = f"New file uploaded!\n\nBucket: {bucket_name}\nFile: {file_name}"

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Message=message,
        Subject="S3 File Upload Notification"
    )

    return {
        'statusCode': 200,
        'body': json.dumps('Email sent successfully!')
    }