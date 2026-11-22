# StudyBuddy Performance Baseline — Before WebSocket

## Environment
- Project: StudyBuddy
- Backend: Django 6.1.2
- Django REST Framework: 3.18.3
- Python: 3.13.5
- Database: SQLite
- Load testing tool: Locust 2.47.0
- Hardware: Intel Core i5-1155G7, 4 cores / 8 logical processors
- RAM: Approximately 20 GB

## Locust Configuration
- Number of users: 100
- Ramp-up: 5 users/second
- Test duration: 5 minutes

## Baseline Results
- Total requests: 5,263
- Failed requests: 0
- Average response time: 3,493.61 ms
- Median response time: 1,200 ms
- P95 response time: 14,000 ms
- P99 response time: 25,000 ms
- Maximum response time: 34,911 ms
- Throughput: 18.5 requests/second

## Notes
This is the preliminary pre-WebSocket performance baseline.
The application uses SQLite.
The test primarily measures existing HTTP API performance.
WebSocket functionality has not yet been implemented.
