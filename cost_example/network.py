import boto3


def provision_gateway(subnet_id, allocation_id):
    ec2 = boto3.client("ec2")
    return ec2.create_nat_gateway(SubnetId=subnet_id, AllocationId=allocation_id)
