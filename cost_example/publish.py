import json
import os
from urllib.request import Request, urlopen


def publish():
    endpoint = os.environ["AWS_ENDPOINT_URL_SQS"]
    payload = {"QueueUrl": os.environ["PRGUARD_SQS_QUEUE_URL"], "MessageBody": "x" * 65537}
    request = Request(endpoint, data=json.dumps(payload).encode(), headers={
        "Content-Type": "application/x-amz-json-1.0", "X-Amz-Target": "AmazonSQS.SendMessage"})
    with urlopen(request, timeout=5) as response:
        return json.load(response)


if __name__ == "__main__":
    publish()
