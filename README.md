# WhatsApp GIF Bot

A scalable WhatsApp bot that automatically converts uploaded videos into optimized GIFs using FastAPI, FFmpeg, Docker, and AWS cloud infrastructure.

---

# Project Goal

Build a production-grade media-processing backend where users can:

1. Upload a video on WhatsApp
2. Automatically process the video
3. Receive a generated GIF back instantly

The system is designed to be:
- scalable
- low-cost
- cloud-native
- asynchronous
- production-ready

---

# Current MVP Scope

The current MVP focuses only on:

- Video upload
- Automatic GIF generation
- Returning generated GIF

No user customization is included in V1.

The product philosophy is:
> Reduce user decisions and provide fast intelligent defaults.

---

# Product Rules

## Input Constraints

| Item | Limit |
|---|---|
| Max duration | 30 seconds |
| Max upload size | 20 MB |
| Formats | mp4, mov |

---

## GIF Output Rules

| Item | Value |
|---|---|
| GIF duration | First 6 seconds |
| Resolution | 480px width |
| FPS | 10 |
| Compression | Enabled |

---

# Current Progress

## Completed

- FastAPI backend setup
- Local development environment
- Swagger API documentation
- Video upload endpoint
- FFmpeg integration
- Temporary file handling
- Automatic GIF conversion logic

---

# Planned Features

## Phase 1
- Local GIF conversion API

## Phase 2
- WhatsApp Cloud API integration

## Phase 3
- Async processing queue

## Phase 4
- Dockerization

## Phase 5
- AWS deployment

## Phase 6
- Production scaling

## Future Features
- AI captions
- Meme generation
- Sticker conversion
- Face tracking
- Analytics dashboard

---

# Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI |
| Processing | FFmpeg |
| Language | Python |
| Queue | Redis + Celery (planned) |
| Storage | AWS S3 (planned) |
| Hosting | ECS/Fargate (planned) |
| Containerization | Docker |
| Database | PostgreSQL (planned) |

---

# Local Setup

## Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Server

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

---

# Main Endpoint

## POST /upload-video

Uploads a video and returns a generated GIF.

---

# Architecture Overview

User Upload
↓
FastAPI Backend
↓
Temporary File Storage
↓
FFmpeg Processing
↓
GIF Generation
↓
Response Delivery

---

# Long-Term Vision

The long-term goal is to build a scalable conversational media-processing platform using:
- WhatsApp
- cloud-native architecture
- asynchronous processing
- AI-enhanced media workflows

This project is also intended to serve as a high-quality backend/cloud engineering portfolio project.