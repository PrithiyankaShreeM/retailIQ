
import os
from functools import lru_cache

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

BUCKET_NAME = "retailiq-files"


@lru_cache(maxsize=1)
def get_supabase_client():
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_SECRET_KEY")

    if not supabase_url or not supabase_key:
        raise RuntimeError("Supabase credentials are missing.")

    return create_client(supabase_url, supabase_key)


def upload_file(file_path, storage_path, content_type):
    client = get_supabase_client()

    with open(file_path, "rb") as file:
        response = client.storage.from_(BUCKET_NAME).upload(
            path=storage_path,
            file=file,
            file_options={
                "content-type": content_type,
                "upsert": "false"
            }
        )

    return response
def upload_bytes(file_content, storage_path, content_type):
    client = get_supabase_client()

    response = client.storage.from_(BUCKET_NAME).upload(
        path=storage_path,
        file=file_content,
        file_options={
            "content-type": content_type,
            "upsert": "false"
        }
    )

    return response