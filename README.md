# Production-Ready Webhook Infrastructure on Bare-Metal Linux

A secure, monitored, and performance-tested webhook infrastructure built using **FastAPI, Gunicorn, NGINX, Prometheus, and Grafana**, deployed directly on a bare-metal Linux server without Docker.

This project focuses on implementing production-level backend infrastructure practices, including API security, rate limiting, request handling, monitoring, intrusion prevention, and Linux service management.

## Project Overview

Webhooks and API endpoints can become targets for brute-force attempts, excessive requests, and suspicious traffic. This project explores how multiple infrastructure and security layers can work together to protect backend services while maintaining performance and observability.

The application runs through Gunicorn with four Uvicorn workers, behind an NGINX reverse proxy. Security mechanisms such as API key authentication, HMAC-SHA256 signature verification, NGINX rate limiting, UFW, and Fail2Ban provide multiple layers of protection.

Prometheus and Grafana are integrated to monitor application metrics, request rates, latency, and errors.

## Architecture

```text
                  Incoming HTTP Requests
                           |
                           v
                    NGINX Reverse Proxy
                           |
                    Rate Limiting
                           |
                           v
                 Gunicorn (4 Workers)
                   Uvicorn Workers
                           |
                           v
                    FastAPI Application
                           |
              +------------+------------+
              |                         |
              v                         v
       API Key Authentication    HMAC-SHA256
                                Verification

              Infrastructure Monitoring
                           |
              +------------+------------+
              |                         |
              v                         v
          Prometheus                 Grafana
          Metrics                    Dashboard

              Security & Protection
                           |
              +------------+------------+
              |                         |
              v                         v
             UFW                    Fail2Ban
          Firewall              IP Protection

              Linux Service Management
                           |
                  systemd Services
                           |
              +------------+------------+
              |            |            |
              v            v            v
           FastAPI     Prometheus     Grafana
```

## Tech Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Application Server | Gunicorn, Uvicorn |
| Reverse Proxy | NGINX |
| API Security | API Key Authentication, HMAC-SHA256 |
| Rate Limiting | NGINX `limit_req_zone` |
| Firewall | UFW |
| Intrusion Prevention | Fail2Ban |
| Monitoring | Prometheus |
| Visualization | Grafana |
| Service Management | systemd |
| Logging | journalctl, NGINX Access/Error Logs |
| Load Testing | wrk |
| Operating System | Linux (Bare Metal) |

## Key Features

### 1. Backend Deployment

- Deployed FastAPI directly on a bare-metal Linux server.
- Configured Gunicorn with four Uvicorn workers.
- Used NGINX as a reverse proxy.
- Configured application execution and restart management through systemd.
- Deployed without Docker or containerization.

### 2. API Security

Implemented multiple security layers to protect webhook endpoints:

- **API Key Authentication:** Restricts unauthorized access to protected endpoints.
- **HMAC-SHA256 Verification:** Validates webhook signatures to verify message integrity and authenticity.
- **NGINX Rate Limiting:** Restricts excessive incoming requests using `limit_req_zone`.
- **UFW Firewall:** Controls incoming and outgoing network traffic.
- **Fail2Ban:** Monitors suspicious activity through logs and blocks offending IP addresses.

### 3. Monitoring & Observability

Integrated Prometheus and Grafana for application monitoring.

- Prometheus metrics endpoint (`/metrics`).
- Request rate monitoring.
- Request latency tracking.
- HTTP error monitoring.
- Grafana dashboard for visualizing application metrics.
- NGINX access and error log monitoring.
- Application logs through `journalctl`.

### 4. Independent systemd Services

Configured the following components as independent systemd services:

- FastAPI / Gunicorn application
- Prometheus
- Grafana

This approach provides independent service management, automatic restart capabilities, and easier troubleshooting.

It also keeps monitoring services separate from the application lifecycle.

### 5. Load Testing

Used `wrk` to generate 100 HTTP requests against the webhook endpoint to investigate how the infrastructure responds to repeated requests.

Testing focused on:

- NGINX rate-limiting behavior.
- Request handling under repeated traffic.
- Application response behavior.
- Security layer responses to excessive requests.

## Grafana Dashboard

The project includes a Grafana dashboard screenshot demonstrating the monitoring setup and application metrics.

![Grafana Monitoring Dashboard](screenshots/grafana-dashboard.png)

<img width="1255" height="333" alt="panel_4" src="https://github.com/user-attachments/assets/0dae1a5d-3cc7-4d11-8aac-fd634932acb0" />
<img width="1253" height="336" alt="panel_1" src="https://github.com/user-attachments/assets/be96c339-1e1f-4cd3-912d-84c1e6f1dc8f" />
<img width="1251" height="364" alt="panel_2" src="https://github.com/user-attachments/assets/ce810db2-28e8-4039-a3fd-6e9091d146e2" />
<img width="1247" height="329" alt="panel_3" src="https://github.com/user-attachments/assets/bcd5515b-96aa-4daa-8e2e-d8804b79dcd0" />


## What I Learned

Working on this project provided hands-on experience with:

- Deploying Python backend applications on bare-metal Linux.
- Configuring Gunicorn and Uvicorn for concurrent request handling.
- Securing webhook endpoints using API keys and HMAC signatures.
- Implementing NGINX reverse proxy and rate limiting.
- Configuring UFW and Fail2Ban for infrastructure protection.
- Monitoring application performance using Prometheus and Grafana.
- Managing independent Linux services through systemd.
- Troubleshooting using journalctl and NGINX logs.
- Performing HTTP load testing with wrk.

## Future Improvements

- Integrate centralized log aggregation.
- Implement more advanced traffic analysis and alerting.
- Add automated deployment and configuration management.
- Introduce additional stress testing and performance benchmarks.
- Implement automated security testing for webhook endpoints.

## Conclusion

This project demonstrates a practical approach to building and securing backend webhook infrastructure on Linux without relying on Docker.

It combines backend development, Linux system administration, API security, traffic management, monitoring, and performance testing into a single infrastructure implementation.

**Focus Areas:** Backend Engineering | Linux Administration | API Security | DevOps | Monitoring & Observability | Infrastructure Engineering

---

**Author:** Umer Saleem

**GitHub:** [github.com/umr-se](https://github.com/umr-se)
