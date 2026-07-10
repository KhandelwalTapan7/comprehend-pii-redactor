"""
aws_client.py — creates and caches the boto3 Comprehend client.

Kept separate from business logic so credentials/session setup can be
changed in one place (e.g. adding a profile name, an assumed role, or
a different region) without touching the rest of the app.
"""

import boto3
import streamlit as st

from config import REGION


@st.cache_resource
def get_comprehend_client(region: str = REGION):
    """Return a cached boto3 Comprehend client for the given region."""
    return boto3.client(service_name="comprehend", region_name=region)
