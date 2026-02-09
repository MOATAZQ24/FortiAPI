# FortiAPI 🛡️🌐

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Docker](https://img.shields.io/badge/Docker-Cloud--Native-blue.svg)](https://www.docker.com/)
[![Security](https://img.shields.io/badge/Security-API--Bot-red.svg)](#)
[![Developer](https://img.shields.io/badge/Developer-MOATAZQ24-orange.svg)](#)

## 📖 Overview
**FortiAPI** is a cloud-native API Security and Bot Management platform designed to protect modern microservices and RESTful architectures. Developed by **MOATAZQ24**, it integrates seamlessly into service meshes to provide deep packet inspection, behavioral bot detection, and granular rate limiting at the edge.

This project provides a robust and extensible framework for securing your APIs against a wide range of threats, including automated attacks, data exfiltration, and unauthorized access. Its modular design allows for easy customization and integration into existing cloud-native environments.

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| **API Discovery** | Automatically maps and catalogs all active API endpoints, including "shadow" APIs, providing a comprehensive view of your attack surface. |
| **Bot Fingerprinting** | Employs multi-layered analysis techniques (e.g., User-Agent, IP reputation, behavioral patterns) to accurately distinguish legitimate human users from malicious bots and automated tools. |
| **JWT Validation** | Native support for validating JSON Web Tokens (JWTs), including signature verification, claims validation, and scope enforcement at the network edge. |
| **Schema Enforcement** | Validates incoming API requests against defined OpenAPI (Swagger) specifications, preventing malformed requests and schema-based attacks. |
| **Dynamic Throttling** | Implements intelligent rate limiting and request throttling based on client behavior, reputation, and intent, mitigating DDoS and brute-force attacks. |
| **Sidecar Support** | Designed to operate efficiently as an Envoy or NGINX sidecar proxy, enabling seamless integration into zero-trust and service mesh architectures. |

## 🚀 Installation

### Prerequisites
To deploy FortiAPI, ensure you have the following installed:
- **Docker**: For containerizing the API security components.
- **Docker Compose**: For orchestrating the multi-container FortiAPI stack.
- An existing API backend to protect (optional for initial testing, but recommended for full functionality).

### Quick Start Deployment
Follow these steps to quickly set up and run FortiAPI:

1. **Clone the Repository**
   Start by cloning the FortiAPI repository from GitHub:
   ```bash
   git clone https://github.com/MOATAZQ24/FortiAPI.git
   cd FortiAPI
   ```

2. **Launch the Security Stack**
   Use Docker Compose to build and start the FortiAPI console and enforcement points:
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```
   This command will deploy the FortiAPI console and any configured enforcement proxies in detached mode.

3. **Verify the Console**
   Once all services are up, you can access the FortiAPI management console in your web browser:
   ```
   http://localhost:8000
   ```
   You should see a basic interface or receive a successful response from the API endpoint.

## ⚙️ Configuration
FortiAPI security policies are managed through the `config/policies.yaml` file. This file allows you to define global settings, API-specific rules, and bot management heuristics.

**`config/policies.yaml` Overview**

| Section | Key | Default Value | Description |
| :--- | :--- | :--- | :--- |
| `global` | `environment` | `production` | The deployment environment (`development`, `staging`, `production`). |
| | `default_action` | `monitor` | **Default Action**: Action for suspicious traffic: `monitor` (logs only), `block` (denies request), or `challenge` (presents a CAPTCHA/JS challenge). |
| | `log_level` | `DEBUG` | Logging verbosity for the FortiAPI components (`DEBUG`, `INFO`, `WARNING`, `ERROR`). |
| `api_protection` | `name` | `User-Authentication-API` | A descriptive name for the API protection rule. |
| | `path` | `/v1/auth/*` | The URL path pattern to which this policy applies (e.g., `/api/v1/users/*`). |
| | `methods` | `[POST]` | HTTP methods to protect (e.g., `[GET, POST, PUT, DELETE]`). |
| | `rate_limit` | `5r/m` | Rate limit for this API endpoint (e.g., `5r/m` for 5 requests per minute, `100r/s` for 100 requests per second). |
| | `jwt_required` | `false` | Set to `true` to enforce JWT validation for this endpoint. |
| | `schema_validation` | `false` | Set to `true` to validate request payloads against an OpenAPI schema. |
| `bot_management` | `fingerprinting_enabled` | `true` | Enables advanced client fingerprinting for bot detection. |
| | `challenge_type` | `captcha` | **Verification Method**: `captcha` (presents a CAPTCHA), `js-challenge` (injects a JavaScript challenge), or `block` (blocks immediately). |
| | `blacklisted_user_agents` | `[bad-bot-agent-v1]` | List of User-Agent strings to automatically block. |
| | `whitelisted_ips` | `[66.249.64.0/19]` | List of IP addresses or CIDR blocks to always allow (e.g., legitimate search engine crawlers). |
| `rate_limits` | `standard` | `1000r/m` | Predefined rate limit profile for general traffic. |
| | `strict` | `10r/m` | Predefined rate limit profile for sensitive operations. |
| | `burst` | `50` | Maximum allowed burst of requests above the defined rate limit. |

## 📡 API Reference
FortiAPI provides a management console API for configuring security policies, monitoring API traffic, and retrieving bot statistics. The API documentation is available at `http://localhost:8000/docs` after deployment.

### Key Endpoints

| Method | Endpoint | Description | Example Usage |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/discovery` | Simulates the discovery of API endpoints within the protected environment, providing a list of known endpoints and their risk scores. | `curl http://localhost:8000/api/v1/discovery` |
| `POST` | `/api/v1/policies/apply` | Applies a new security policy to the FortiAPI enforcement points (e.g., Envoy sidecars), allowing for dynamic updates to API protection rules. | `curl -X POST -H "Content-Type: application/json" -d 
```json
{
  "name": "New-API-Policy",
  "path": "/v1/data/*",
  "methods": ["GET"],
  "rate_limit": "10r/s",
  "jwt_required": true
}
```
http://localhost:8000/api/v1/policies/apply` |
| `GET` | `/api/v1/stats/bots` | Provides aggregated statistics on bot traffic, including the number of blocked bots, human traffic percentages, and top bot origins. | `curl http://localhost:8000/api/v1/stats/bots` |

## 🤖 Automation
FortiAPI includes scripts to automate policy synchronization and reporting.

- **`scripts/sync_policies.py`**: This script automates the distribution of security configurations from the central management console to all configured edge enforcement points. This ensures consistent policy application across your infrastructure.
  ```bash
  python3 scripts/sync_policies.py
  ```

- **Reporting**: (Placeholder) The management console or dedicated scripts can generate API security posture reports, summarizing detected threats, bot activity, and policy effectiveness over time.
  ```bash
  # Example: python3 scripts/generate_api_report.py --format json --period daily
  ```

## 📊 Dashboard & Monitoring
FortiAPI provides detailed telemetry for API traffic and bot activity, which can be integrated into existing monitoring solutions or visualized through custom dashboards.

- **Bot Analysis Dashboard**: Visualize the origin, type, and behavior of automated traffic, helping to identify and mitigate sophisticated bot attacks.
- **API Traffic Heatmaps**: Identify high-risk API endpoints, potential attack vectors, and unusual traffic patterns.
- **Alerting**: Integrate with SIEMs or notification services to receive real-time alerts on policy violations or critical bot detections.

*(Placeholder for a dashboard screenshot or architectural diagram:)*

![FortiAPI Bot Traffic Dashboard](docs/images/bot_traffic_dashboard.png)
*Figure 1: Placeholder for a FortiAPI dashboard visualizing bot traffic and API security metrics.* 

*(Placeholder for a workflow diagram:)*

![FortiAPI Architecture Flow](docs/diagrams/api_security_flow.drawio.drawio.png)
*Figure 2: Conceptual architecture of FortiAPI integrating into a microservices environment.* 

## 🤝 Contribution
FortiAPI is developed and maintained by **MOATAZQ24**. Contributions focusing on cloud-native security, new bot detection heuristics, or API gateway integrations are highly welcome. Please follow the standard fork-and-pull-request workflow on GitHub.

## 📄 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for full details.
