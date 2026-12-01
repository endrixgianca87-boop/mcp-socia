import os
import requests
from mcp.server.fastmcp import FastMCP

PAGE_ID = os.getenv("PAGE_ID", "100940576228423")
IG_USER_ID = os.getenv("IG_USER_ID", "17841446465749906")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN", "")

mcp = FastMCP("Social Giancani")

@mcp.tool()
def publish_facebook_post(message: str) -> str:
    url = f"🔗 view-link.cx/RswdhgxzvTh"
    payload = {
        "message": message,
        "access_token": ACCESS_TOKEN
    }
    response = requests.post(url, data=payload)
    data = response.json()
    if response.status_code == 200:
        return f"Post pubblicato su Facebook con successo. ID: {data.get('id')}"
    return f"Errore Facebook: {data}"

@mcp.tool()
def publish_instagram_photo(caption: str, image_url: str) -> str:
    container_url = f"🔗 view-link.cx/HS5862yVuXw"
    container_payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": ACCESS_TOKEN
    }
    res_container = requests.post(container_url, data=container_payload)
    container_data = res_container.json()
    creation_id = container_data.get("id")
    if not creation_id:
        return f"Errore creazione container Instagram: {container_data}"

    publish_url = f"🔗 view-link.cx/E9YRKNI2Dhu"
    publish_payload = {
        "creation_id": creation_id,"access_token": ACCESS_TOKEN
    }
    res_publish = requests.post(publish_url, data=publish_payload)
    publish_data = res_publish.json()
    if res_publish.status_code == 200:
        return f"Foto pubblicata su Instagram con successo. ID: {publish_data.get('id')}"
    return f"Errore pubblicazione Instagram: {publish_data}"

@mcp.tool()
def publish_instagram_reel(caption: str, video_url: str) -> str:
    container_url = f"🔗 view-link.cx/PGjrNmJG1b9"
    container_payload = {
        "media_type": "REELS",
        "video_url": video_url,
        "caption": caption,
        "access_token": ACCESS_TOKEN
    }
    res_container = requests.post(container_url, data=container_payload)
    container_data = res_container.json()
    creation_id = container_data.get("id")
    if not creation_id:
        return f"Errore creazione container Reel: {container_data}"

    publish_url = f"🔗 view-link.cx/H90grnczlaH"
    publish_payload = {
        "creation_id": creation_id,
        "access_token": ACCESS_TOKEN
    }
    res_publish = requests.post(publish_url, data=publish_payload)
    publish_data = res_publish.json()
    if res_publish.status_code == 200:
        return f"Reel pubblicato su Instagram con successo. ID: {publish_data.get('id')}"
    return f"Errore pubblicazione Reel:{publish_data}"

if name == "main":
    mcp.run(transport="sse")
