import boto3

cw = boto3.client('cloudwatch')
ec2 = boto3.client('ec2')

instances = ec2.describe_instances()

for r in instances['Reservations']:
    for i in r['Instances']:
        iid = i['InstanceId']
        print(f"Instance: {iid}")

        metrics = cw.get_metric_statistics(
            Namespace='AWS/EC2',
            MetricName='CPUUtilization',
            Dimensions=[{'Name': 'InstanceId', 'Value': iid}],
            StartTime='2024-12-01T00:00:00Z',
            EndTime='2024-12-31T23:59:59Z',
            Period=300,
            Statistics=['Average']
        )
        print(metrics['Datapoints'])
