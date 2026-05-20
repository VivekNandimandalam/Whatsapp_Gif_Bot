# System Architecture

## High-Level Goal

Build a scalable asynchronous WhatsApp media-processing system capable of converting uploaded videos into GIFs automatically.

---

# Core Workflow

User uploads video
↓
WhatsApp Cloud API receives message
↓
Webhook triggers FastAPI backend
↓
Backend validates media
↓
Video stored temporarily
↓
Background worker processes GIF
↓
GIF stored temporarily
↓
GIF returned to user
↓
Temporary files deleted

---

# MVP Architecture

WhatsApp User
↓
FastAPI Backend
↓
FFmpeg Processing
↓
Generated GIF Response

---

# Production Architecture

WhatsApp User
↓
WhatsApp Cloud API
↓
API Gateway / Load Balancer
↓
FastAPI Service (ECS/Fargate)
↓
Redis Queue
↓
GIF Worker Service
↓
FFmpeg Processing
↓
AWS S3 Storage
↓
WhatsApp Delivery API

---

# Important Engineering Decisions

## 1. Async Processing

FFmpeg processing should NOT run directly inside API request lifecycle in production.

Reason:
- CPU intensive
- blocks API
- causes timeouts

Production solution:
- Redis queue
- background workers

---

## 2. Temporary Storage

Uploads and GIFs are temporary.

Files must:
- auto-delete after processing
- never persist permanently

Reason:
- lower storage cost
- privacy
- scalability

---

## 3. Video Constraints

Input:
- ≤ 30 sec
- ≤ 20 MB

Output:
- 6 sec GIF
- 480px width
- 10 FPS

Reason:
- lower compute cost
- faster responses
- predictable scaling

---

# Planned AWS Infrastructure

| Service | Purpose |
|---|---|
| ECS/Fargate | API hosting |
| Redis | Queue |
| S3 | Temporary storage |
| CloudWatch | Logging |
| IAM | Permissions |
| Route53 | Domain |
| ECR | Docker images |

---

# Queue Workflow (Planned)

Webhook receives upload
↓
Job added to Redis queue
↓
Worker picks job
↓
FFmpeg converts media
↓
GIF uploaded to storage
↓
User receives response

---

# Security Considerations

- Validate MIME types
- Validate upload size
- Rate limiting
- Webhook verification
- Temporary file cleanup
- Error logging

---

# Scaling Strategy

## Early Stage
Single EC2 instance running:
- FastAPI
- Redis
- Worker

## Growth Stage
Move to:
- ECS/Fargate
- autoscaling workers
- S3 storage
- Redis cluster

---

# Future Expansion

Possible future features:
- AI meme generation
- Video summarization
- Face tracking
- Animated stickers
- AI subtitle generation
- Multi-language support