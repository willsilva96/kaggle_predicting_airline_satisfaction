import boto3
from typing import Literal
from utils import get_env_var

ConnectionMode = Literal["local","production"]

def get_s3_connection(
        mode: ConnectionMode = "local",
        service = None
):
    try:
        region_name = get_env_var("AWS_DEFAULT_REGION")

        aws_endpoint_floci = get_env_var("AWS_FLOCI_ENDPOINT")
        aws_access_key_id_floci = get_env_var("AWS_FLOCI_KEY_ID")
        aws_secret_access_key_floci = get_env_var("AWS_FLOCI_SECRET_ACCESS_KEY")

        aws_access_key_id = get_env_var("AWS_KEY_ID")
        aws_secret_access_key = get_env_var("AWS_SECRET_ACCESS_KEY")

        if service is None:
            return []

        if mode == "local":
            s3_client = boto3.client(
                service_name=service,
                region_name=region_name,
                endpoint_url=aws_endpoint_floci,
                aws_access_key_id=aws_access_key_id_floci,
                aws_secret_access_key=aws_secret_access_key_floci
            )

        else:
            return []


        return s3_client

    except Exception as e:
        print(f"[ERROR] Failed to connect to {service} in ({mode}): {e}")