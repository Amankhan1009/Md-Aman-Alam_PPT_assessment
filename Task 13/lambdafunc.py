import json
import boto3

ec2 = boto3.client('ec2')

INSTANCE_ID = "YOUR_INSTANCE_ID"

def lambda_handler(event, context):
    
    action = event.get("queryStringParameters", {}).get("action")

    if action == "start":
        ec2.start_instances(InstanceIds=[INSTANCE_ID])
        return {
            "statusCode": 200,
            "body": json.dumps("EC2 Instance Started Successfully")
        }
    
    elif action == "stop":
        ec2.stop_instances(InstanceIds=[INSTANCE_ID])
        return {
            "statusCode": 200,
            "body": json.dumps("EC2 Instance Stopped Successfully")
        }
    
    else:
        return {
            "statusCode": 400,
            "body": json.dumps("Invalid action. Use ?action=start or ?action=stop")
        }