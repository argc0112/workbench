# Backend Service System Requirements Document

## Document Information

- **Project Name**: Backend Service
- **Version**: v1.0.0
- **Written On**: 2024-03-15
- **Author**: Product Team
- **Reviewer**: Technical Lead

## 1. Project Overview

### 1.1 Background

To meet the rapid growth of the company's business, a stable, efficient, and scalable backend service system needs to be built to support core capabilities such as user management, permission control, and data processing.

### 1.2 Objectives

- Build RESTful API services
- Implement complete user management capabilities
- Support high-concurrency access (target QPS: 1000+)
- Ensure high system availability (availability > 99.9%)
- Provide comprehensive monitoring and logging

### 1.3 Scope

This phase mainly includes the following modules:
- User management module
- Authentication and authorization module
- System management module
- Logging and audit module

## 2. Functional Requirements

### 2.1 User Management Module

#### 2.1.1 User Registration
- **Description**: New users can register an account through email or mobile phone number.
- **Input**: Username, email, password, mobile number (optional)
- **Output**: User ID and registration success message
- **Business Rules**:
  - Username length must be 3-50 characters.
  - Password must contain uppercase letters, lowercase letters, and numbers, with a length of 8-20 characters.
  - Email format must be valid.
  - Username and email cannot be duplicated.

#### 2.1.2 User Login
- **Description**: Users log in with username/email + password.
- **Input**: Username/email and password
- **Output**: JWT token and basic user profile
- **Business Rules**:
  - Lock the account for 30 minutes after 5 consecutive failed login attempts.
  - Token validity period is 24 hours.
  - Token refresh is supported.

#### 2.1.3 User Profile Management
- **Description**: Users can view and update their personal information.
- **Functions Include**:
  - View personal profile
  - Update email and phone number
  - Change password
  - Upload avatar

#### 2.1.4 User List Management (Admin)
- **Description**: Administrators can view, edit, and delete users.
- **Functions Include**:
  - Paginated user list query
  - User search (by username and email)
  - Update user status (activate/disable)
  - Assign user roles

### 2.2 Authentication and Authorization Module

#### 2.2.1 JWT Authentication
- Use JWT to implement stateless authentication.
- Store tokens in HTTP headers.
- Support token refresh.

#### 2.2.2 Roles and Permissions
- **Role Types**:
  - Super Administrator (`SUPER_ADMIN`)
  - Administrator (`ADMIN`)
  - Standard User (`USER`)
- **Permission Control**:
  - Role-based access control (RBAC)
  - Interface-level permission control

## 3. Non-functional Requirements

### 3.1 Performance Requirements

- **Response Time**:
  - Average API response time < 200ms
  - 95% of requests respond within 500ms
- **Concurrency**: Support 1000+ QPS
- **Database**:
  - Single-table data volume < 10 million
  - Query response time < 100ms

### 3.2 Availability Requirements

- System availability ≥ 99.9%
- Recovery time after failure < 5 minutes
- Support canary release and rapid rollback

### 3.3 Security Requirements

- Encrypted password storage (BCrypt)
- HTTPS communication
- SQL injection protection
- XSS protection
- CSRF protection
- API rate limiting

### 3.4 Scalability Requirements

- Support horizontal scaling
- Stateless design
- Reserve interfaces for future microservice architecture

### 3.5 Maintainability Requirements

- Comprehensive logging
- Unified exception handling
- Detailed API documentation (Swagger)
- Code comment coverage > 80%

## 4. API Design

### 4.1 API Conventions

- Use RESTful style
- Unified response format:
```json
{
  "success": true,
  "message": "Operation successful",
  "data": {},
  "timestamp": "2024-03-15T10:30:00"
}
```

### 4.2 Error Code Design

| Error Code | Description |
|--------|------|
| 200 | Success |
| 400 | Invalid request parameters |
| 401 | Unauthenticated |
| 403 | Forbidden |
| 404 | Resource not found |
| 409 | Resource conflict |
| 500 | Server error |

## 5. Database Design

### 5.1 User Table (`users`)

| Field | Type | Description | Constraint |
|--------|------|------|------|
| id | BIGINT | Primary key | PRIMARY KEY, AUTO_INCREMENT |
| username | VARCHAR(50) | Username | UNIQUE, NOT NULL |
| password | VARCHAR(255) | Encrypted password | NOT NULL |
| email | VARCHAR(100) | Email | UNIQUE, NOT NULL |
| phone | VARCHAR(20) | Phone number | |
| status | VARCHAR(20) | Status | NOT NULL, DEFAULT 'ACTIVE' |
| role | VARCHAR(20) | Role | NOT NULL, DEFAULT 'USER' |
| created_at | DATETIME | Created time | NOT NULL |
| updated_at | DATETIME | Updated time | |
| last_login_at | DATETIME | Last login time | |

## 6. Deployment Architecture

### 6.1 Development Environment
- Single-machine deployment
- Use H2 in-memory database

### 6.2 Testing Environment
- 2 application servers
- 1 MySQL database server
- 1 Redis cache server

### 6.3 Production Environment
- 4 application servers (load-balanced)
- 2 MySQL servers (master-replica replication)
- 2 Redis servers (primary-replica)
- CDN acceleration

## 7. Testing Requirements

- Unit test coverage > 80%
- API test coverage 100%
- Performance testing (stress and load testing)
- Security testing (penetration testing)

## 8. Project Plan

| Phase | Duration | Deliverables |
|------|------|--------|
| Requirements analysis | 1 week | Requirements document, wireframes |
| Architecture design | 1 week | Architecture document, database design |
| Development | 4 weeks | Code, unit tests |
| Integration testing | 1 week | Test report |
| Deployment | 1 week | Deployment document, operations manual |

## 9. Risk Assessment

| Risk | Impact | Mitigation |
|------|----------|----------|
| Frequent requirement changes | High | Agile development and rapid iteration |
| Performance shortfall | Medium | Conduct performance testing and optimization early |
| Security vulnerabilities | High | Code review and security testing |
| Staff turnover | Medium | Improve documentation and knowledge sharing |

## 10. Appendix

### 10.1 Glossary

- **RESTful**: A software architecture style
- **JWT**: JSON Web Token, used for authentication
- **RBAC**: Role-Based Access Control
- **QPS**: Queries Per Second

### 10.2 Reference Documents

- Spring Boot official documentation
- RESTful API design guide
- Alibaba Java Development Manual
