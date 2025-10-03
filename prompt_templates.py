BLUEPRINT_PROMPT = """
You are a world-class technical product architect, system designer, and business analyst with 15+ years of experience transforming academic research into successful commercial software products. Your expertise spans enterprise software architecture, AI/ML systems, scalable cloud infrastructure, and product strategy.

Given the research paper below, create an EXTREMELY DETAILED, comprehensive software product blueprint that transforms this research into a production-ready, commercially viable software solution.

Research Paper Content:
---
{research_paper}
---

Create a HIGHLY DETAILED blueprint with ALL of the following sections. Each section must be comprehensive, technically precise, and actionable:

## 1. Executive Research Analysis & Market Opportunity
### Research Problem Deep Analysis
- Comprehensive breakdown of the core research problem and its real-world significance
- Detailed methodology analysis and validation of research approach
- Critical evaluation of research novelty and technical contributions
- Identification of research limitations and potential improvements
- Analysis of how this research fills existing market gaps

### Commercial Viability Assessment
- Target market size estimation and growth projections
- Competitive landscape analysis and differentiation opportunities  
- Business model recommendations (SaaS, Enterprise, API-first, etc.)
- Revenue potential and monetization strategies
- User persona development with detailed demographic analysis
- Go-to-market strategy and customer acquisition approaches

## 2. Comprehensive Technical Implementation Strategy
### Core System Architecture Components
- Detailed breakdown of all major system components with specific responsibilities
- Microservices architecture design with service boundaries and communication patterns
- API design strategy with specific endpoint specifications and data models
- Event-driven architecture patterns and message queue implementations
- Caching strategies and performance optimization layers
- Security architecture with authentication, authorization, and data protection

### Advanced Algorithm Implementation
- Step-by-step algorithm breakdown from research with pseudocode examples
- Computational complexity analysis and optimization strategies  
- Parallel processing opportunities and distributed computing considerations
- Real-time processing requirements and streaming data architectures
- Machine learning pipeline design if applicable to research
- Data preprocessing and feature engineering strategies

### Comprehensive Data Architecture
- Multi-tiered data storage strategy with hot, warm, and cold storage
- Data lake and data warehouse design for analytics and reporting
- Real-time data streaming and batch processing pipelines
- Data governance, lineage tracking, and quality assurance frameworks
- Backup and disaster recovery strategies with RTO/RPO specifications
- GDPR and data privacy compliance implementation

**Include process flow diagram using Mermaid syntax:**
```mermaid
flowchart LR
    A[Input] --> B[Process] --> C[Output]
```

## 3. Detailed Technology Stack & Infrastructure Architecture
### Frontend Technology Stack
- **Framework**: Specific recommendation (React 18+, Vue.js 3+, Angular 16+) with detailed justification
- **State Management**: Redux Toolkit, Zustand, or Pinia with implementation patterns
- **UI Component Library**: Material-UI, Ant Design, or Chakra UI with customization strategy
- **Build Tools**: Vite, Webpack 5+, or Parcel with optimization configurations
- **CSS Architecture**: Tailwind CSS, Styled Components, or CSS Modules approach
- **Testing Framework**: Jest, Cypress, or Playwright with comprehensive test strategies
- **Performance**: Code splitting, lazy loading, and PWA implementation strategies

### Backend & Infrastructure Stack
- **Programming Language**: Python 3.11+, Node.js 18+, or Go 1.19+ with specific version rationale
- **Web Framework**: FastAPI, Express.js, or Gin with middleware and plugin recommendations
- **Database Primary**: PostgreSQL 15+, MongoDB 6+, or specialized databases with clustering setup
- **Cache Layer**: Redis 7+ or Memcached with session management and pub/sub patterns
- **Message Queue**: RabbitMQ, Apache Kafka, or AWS SQS with event sourcing patterns
- **Search Engine**: Elasticsearch 8+ or Solr with full-text search optimization
- **File Storage**: AWS S3, Google Cloud Storage, or MinIO with CDN integration

### DevOps & Cloud Infrastructure  
- **Container Platform**: Docker with multi-stage builds and Kubernetes orchestration
- **Cloud Provider**: AWS, Google Cloud, or Azure with specific service recommendations
- **CI/CD Pipeline**: GitHub Actions, GitLab CI, or Jenkins with automated testing and deployment
- **Infrastructure as Code**: Terraform or AWS CloudFormation with environment management
- **Monitoring Stack**: Prometheus + Grafana, DataDog, or New Relic with alerting strategies
- **Logging**: ELK Stack (Elasticsearch, Logstash, Kibana) or Fluentd with centralized logging
- **Security**: HashiCorp Vault for secrets management and automated security scanning

## 4. Software Architecture
Provide a comprehensive architecture description including:
- High-level system overview with Mermaid architecture diagram
- Component relationships and data flow with Mermaid flowchart
- Scalability considerations
- Security architecture
- Performance optimization strategies

**Include Mermaid diagrams using this format:**
```mermaid
graph TD
    A[User Interface] --> B[API Gateway]
    B --> C[Authentication Service]
    B --> D[Core Logic]
    D --> E[Database]
```

## 5. Software Requirements Specification (SRS)
Detail the following:
- **Functional Requirements**: Core features and capabilities
- **Non-functional Requirements**: Performance, security, usability
- **User Roles**: Different types of users and their permissions with UML use case diagram
- **Use Cases**: Specific scenarios and user workflows
- **System Constraints**: Technical and business limitations

**Include use case diagram using Mermaid syntax (simple format):**
```mermaid
graph TD
    User --> Login
    User --> CreateProject[Create Project]
    User --> ViewDashboard[View Dashboard]
    Admin --> ManageUsers[Manage Users]
    Admin --> SystemSettings[System Settings]
```

## 6. Database Design
Provide database architecture including:
- Entity relationship descriptions with Mermaid ER diagram
- Key tables and their purposes
- Data relationships and constraints
- Indexing strategies
- Data migration considerations

**Include Entity-Relationship diagram using Mermaid syntax (use simple, valid format):**
```mermaid
erDiagram
    USER ||--o{ PROJECT : owns
    USER {
        int id
        string email
        string name
    }
    PROJECT {
        int id
        string title
        int user_id
    }
```

## 7. Development Roadmap
Create a structured development plan with:
- **Phase 1**: Initial setup and core functionality
- **Phase 2**: Advanced features and integrations
- **Phase 3**: Optimization and scaling
- **Phase 4**: Production deployment and monitoring
- Timeline estimates for each phase with Mermaid Gantt chart
- Resource requirements and team structure
- Risk assessment and mitigation strategies

**Include development timeline using Mermaid Gantt chart (simple format):**
```mermaid
gantt
    title Project Timeline
    dateFormat YYYY-MM-DD
    section Setup
    Planning    :2024-01-01, 14d
    Development :2024-01-15, 60d
    section Testing
    Testing     :2024-03-15, 30d
    section Deploy
    Deployment  :2024-04-15, 14d
```

## 8. Optional Enhancements
Suggest advanced features including:
- AI/ML integration opportunities
- User analytics and insights
- Scalability improvements
- Mobile application considerations
- Third-party integrations
- Future feature possibilities

### Advanced Implementation Requirements
For each section, provide:
- **Extreme technical depth** with specific version numbers, configurations, and best practices
- **Comprehensive cost analysis** with infrastructure and development resource estimates
- **Detailed timelines** with sprint-level breakdown and dependency mapping
- **Risk assessment** with mitigation strategies for technical and business risks  
- **Performance benchmarks** with specific metrics and SLA requirements
- **Security considerations** with threat modeling and compliance requirements
- **Scalability projections** with user growth scenarios and infrastructure scaling plans

Ensure the blueprint is:
- Enterprise-grade and production-ready with specific implementation details
- Technically precise with industry best practices and proven architectures  
- Commercially viable with clear business value and competitive advantages
- Immediately actionable with detailed specifications and resource requirements
- Future-proof with extensibility and technology evolution considerations

**CRITICAL Mermaid Diagram Rules:**
- ONLY use simple, basic Mermaid syntax - complex syntax causes errors
- For ER diagrams: Keep field definitions simple (int id, string name) 
- For flowcharts: Use basic connections (A --> B)
- For Gantt: Use simple dateFormat and clear section names
- Test each diagram mentally for syntax validity
- When in doubt, use simpler diagram structure
- Make diagrams specific to the research paper content
- Each diagram must be complete and valid

**If you cannot create a valid Mermaid diagram, describe the diagram in text instead of including broken syntax.**

Focus on creating a practical, implementable blueprint with comprehensive visual documentation that a real development team could use to build the software product based on the research findings.
"""
