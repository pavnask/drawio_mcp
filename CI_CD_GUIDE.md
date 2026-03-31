# DrawIO MCP - CI/CD Integration Guide

Complete guide to integrate DrawIO MCP server into continuous integration and deployment pipelines.

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [GitHub Actions](#github-actions)
3. [GitLab CI](#gitlab-ci)
4. [Jenkins](#jenkins)
5. [CircleCI](#circleci)
6. [Docker Integration](#docker-integration)
7. [Automated Testing](#automated-testing)
8. [Deployment Strategies](#deployment-strategies)
9. [Monitoring & Alerts](#monitoring--alerts)

---

## Overview

### What is CI/CD?

- **CI (Continuous Integration)**: Automatically test code changes
- **CD (Continuous Deployment)**: Automatically deploy working code to production

### Benefits for DrawIO MCP

- ✅ Automatic testing on every commit
- ✅ Catch bugs early in development
- ✅ Consistent code quality
- ✅ Automated deployment to servers
- ✅ Automated diagram generation
- ✅ Performance monitoring

---

## GitHub Actions

### 1. Create GitHub Actions Workflow

Create `.github/workflows/python-tests.yml`:

```yaml
name: Python Tests & Code Quality

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.10', '3.11', '3.12']

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Cache pip dependencies
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('**/pyproject.toml') }}
        restore-keys: |
          ${{ runner.os }}-pip-
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e ".[dev]"
    
    - name: Lint with Ruff
      run: ruff check drawio_mcp/
    
    - name: Format check with Black
      run: black --check drawio_mcp/
    
    - name: Type check with mypy
      run: mypy drawio_mcp/
    
    - name: Run tests with pytest
      run: |
        pytest tests/ -v --cov=drawio_mcp --cov-report=xml
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        files: ./coverage.xml
        fail_ci_if_error: false

  build-diagrams:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e .
    
    - name: Generate sample diagrams
      run: |
        python create_first_diagram.py
        python create_hotel_capability_map.py
        python text_to_diagram.py
    
    - name: Upload diagram artifacts
      uses: actions/upload-artifact@v3
      with:
        name: generated-diagrams
        path: |
          *.drawio
          *.svg
          *.xml
    
    - name: Verify diagram formats
      run: |
        file *.drawio
        file *.svg
```

### 2. Deploy to PyPI (Optional)

Create `.github/workflows/publish.yml`:

```yaml
name: Publish to PyPI

on:
  release:
    types: [created]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install build twine
    
    - name: Build distribution
      run: python -m build
    
    - name: Publish to PyPI
      uses: pypa/gh-action-pypi-publish@release/v1
      with:
        password: ${{ secrets.PYPI_API_TOKEN }}
```

---

## GitLab CI

### Create `.gitlab-ci.yml`

```yaml
stages:
  - test
  - build
  - deploy

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

cache:
  paths:
    - .cache/pip
    - venv/

test:python3.10:
  stage: test
  image: python:3.10
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -e ".[dev]"
  script:
    - ruff check drawio_mcp/
    - black --check drawio_mcp/
    - mypy drawio_mcp/
    - pytest tests/ -v --cov=drawio_mcp --cov-report=term
  coverage: '/(?i)total.*? (100(?:\.0+)?\%|[1-9]?\d(?:\.\d+)?\%)$/'

test:python3.11:
  stage: test
  image: python:3.11
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -e ".[dev]"
  script:
    - pytest tests/ -v

test:python3.12:
  stage: test
  image: python:3.12
  before_script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install -e ".[dev]"
  script:
    - pytest tests/ -v

build_diagrams:
  stage: build
  image: python:3.11
  before_script:
    - pip install -e .
  script:
    - python create_first_diagram.py
    - python create_hotel_capability_map.py
  artifacts:
    paths:
      - "*.drawio"
      - "*.svg"
    expire_in: 30 days

deploy_pip:
  stage: deploy
  image: python:3.11
  script:
    - pip install build twine
    - python -m build
    - twine upload dist/*
  only:
    - tags
```

---

## Jenkins

### Create `Jenkinsfile`

```groovy
pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    source venv/bin/activate
                    pip install --upgrade pip
                    pip install -e ".[dev]"
                '''
            }
        }
        
        stage('Lint') {
            steps {
                sh '''
                    source venv/bin/activate
                    ruff check drawio_mcp/
                '''
            }
        }
        
        stage('Format Check') {
            steps {
                sh '''
                    source venv/bin/activate
                    black --check drawio_mcp/
                '''
            }
        }
        
        stage('Type Check') {
            steps {
                sh '''
                    source venv/bin/activate
                    mypy drawio_mcp/
                '''
            }
        }
        
        stage('Test') {
            steps {
                sh '''
                    source venv/bin/activate
                    pytest tests/ -v --cov=drawio_mcp --cov-report=xml --junitxml=test-results.xml
                '''
            }
        }
        
        stage('Build Diagrams') {
            steps {
                sh '''
                    source venv/bin/activate
                    python create_first_diagram.py
                    python create_hotel_capability_map.py
                '''
            }
        }
        
        stage('Archive') {
            steps {
                archiveArtifacts artifacts: '*.drawio,*.svg', 
                                 allowEmptyArchive: true
                junit 'test-results.xml'
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        failure {
            emailext(
                subject: "DrawIO MCP Pipeline Failed",
                body: "Build failed. Check console output.",
                to: "${env.BUILD_USER_EMAIL}"
            )
        }
    }
}
```

---

## CircleCI

### Create `.circleci/config.yml`

```yaml
version: 2.1

jobs:
  test:
    docker:
      - image: cimg/python:3.11
    steps:
      - checkout
      - restore_cache:
          keys:
            - v1-dependencies-{{ checksum "pyproject.toml" }}
            - v1-dependencies-
      - run:
          name: Install dependencies
          command: |
            python -m venv venv
            . venv/bin/activate
            pip install -e ".[dev]"
      - save_cache:
          paths:
            - ./venv
          key: v1-dependencies-{{ checksum "pyproject.toml" }}
      - run:
          name: Lint
          command: |
            . venv/bin/activate
            ruff check drawio_mcp/
      - run:
          name: Format check
          command: |
            . venv/bin/activate
            black --check drawio_mcp/
      - run:
          name: Type check
          command: |
            . venv/bin/activate
            mypy drawio_mcp/
      - run:
          name: Run tests
          command: |
            . venv/bin/activate
            pytest tests/ -v --cov=drawio_mcp --cov-report=xml
      - store_test_results:
          path: test-results
      - store_artifacts:
          path: coverage.xml

  build-diagrams:
    docker:
      - image: cimg/python:3.11
    steps:
      - checkout
      - run:
          name: Install dependencies
          command: |
            python -m venv venv
            . venv/bin/activate
            pip install -e .
      - run:
          name: Generate diagrams
          command: |
            . venv/bin/activate
            python create_first_diagram.py
            python create_hotel_capability_map.py
      - store_artifacts:
          path: "*.drawio"
          destination: diagrams

workflows:
  version: 2
  test-and-build:
    jobs:
      - test
      - build-diagrams:
          requires:
            - test
```

---

## Docker Integration

### Create `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -e ".[dev]"

# Expose port for MCP server (if running as service)
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "from drawio_mcp.server import app; print('OK')" || exit 1

# Default command
CMD ["python", "-m", "drawio_mcp.server"]
```

### Create `docker-compose.yml`

```yaml
version: '3.8'

services:
  drawio-mcp:
    build: .
    container_name: drawio-mcp-server
    volumes:
      - ./diagrams:/app/diagrams
    environment:
      PYTHONUNBUFFERED: "1"
    ports:
      - "8000:8000"
    restart: unless-stopped
    
  redis:
    image: redis:7-alpine
    container_name: drawio-cache
    ports:
      - "6379:6379"

volumes:
  diagrams:
```

### Build and Run Docker

```bash
# Build image
docker build -t drawio-mcp:latest .

# Run container
docker run -v $(pwd)/diagrams:/app/diagrams drawio-mcp:latest

# Using Docker Compose
docker-compose up -d
```

---

## Automated Testing

### Test Coverage Configuration

Create `pyproject.toml` section:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--cov=drawio_mcp --cov-report=html --cov-report=term-missing"
minversion = "7.0"

[tool.coverage.run]
source = ["drawio_mcp"]
omit = [
    "*/tests/*",
    "*/venv/*",
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:",
]

[tool.mypy]
python_version = "3.10"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = false
```

### GitHub Actions Code Coverage Badge

Add to `README.md`:

```markdown
[![codecov](https://codecov.io/gh/your-username/drawio_mcp/branch/main/graph/badge.svg)](https://codecov.io/gh/your-username/drawio_mcp)
```

---

## Deployment Strategies

### Strategy 1: Serverless (AWS Lambda)

```python
# handler.py
import json
from drawio_mcp.diagram_processor import DrawIOProcessor
from drawio_mcp.templates import DiagramTemplates

def lambda_handler(event, context):
    """AWS Lambda handler for diagram generation."""
    
    template_type = event.get('template', 'flowchart')
    output_name = event.get('output', 'diagram')
    
    try:
        if template_type == 'flowchart':
            DiagramTemplates.create_flowchart_template(f"{output_name}.drawio")
        elif template_type == 'wireframe':
            DiagramTemplates.create_wireframe_template(f"{output_name}.drawio")
        elif template_type == 'er':
            DiagramTemplates.create_er_diagram_template(f"{output_name}.drawio")
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Diagram created successfully',
                'file': f"{output_name}.drawio"
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e)
            })
        }
```

### Strategy 2: Container Deployment (Kubernetes)

Create `k8s-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: drawio-mcp
  labels:
    app: drawio-mcp
spec:
  replicas: 3
  selector:
    matchLabels:
      app: drawio-mcp
  template:
    metadata:
      labels:
        app: drawio-mcp
    spec:
      containers:
      - name: drawio-mcp
        image: your-registry/drawio-mcp:latest
        ports:
        - containerPort: 8000
        env:
        - name: PYTHONUNBUFFERED
          value: "1"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: drawio-mcp-service
spec:
  selector:
    app: drawio-mcp
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

### Strategy 3: Traditional VM/Cloud Server

Create `deploy.sh`:

```bash
#!/bin/bash
set -e

echo "Deploying DrawIO MCP Server..."

# Pull latest code
cd /opt/drawio-mcp
git pull origin main

# Create venv if doesn't exist
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate and install
source venv/bin/activate
pip install -e ".[dev]"

# Run tests
pytest tests/

# Restart service
sudo systemctl restart drawio-mcp

echo "Deployment complete!"
```

Create systemd service `/etc/systemd/system/drawio-mcp.service`:

```ini
[Unit]
Description=DrawIO MCP Server
After=network.target

[Service]
Type=simple
User=drawio
WorkingDirectory=/opt/drawio-mcp
Environment="PATH=/opt/drawio-mcp/venv/bin"
ExecStart=/opt/drawio-mcp/venv/bin/python -m drawio_mcp.server
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable drawio-mcp
sudo systemctl start drawio-mcp
sudo systemctl status drawio-mcp
```

---

## Monitoring & Alerts

### Health Check Endpoint

Add to `drawio_mcp/server.py`:

```python
@app.route("/health")
def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.route("/ready")
def readiness_check():
    """Readiness check for deployment."""
    try:
        # Test basic functionality
        processor = DrawIOProcessor("test.xml")
        return {"ready": True}
    except Exception as e:
        return {"ready": False, "error": str(e)}, 503
```

### Prometheus Metrics

```python
from prometheus_client import Counter, Histogram
import time

diagram_generated = Counter(
    'diagrams_generated_total', 
    'Total diagrams generated'
)
generation_time = Histogram(
    'diagram_generation_seconds',
    'Time to generate diagram'
)

@diagram_generated.track_inprogress()
@generation_time.time()
def create_diagram(template_type):
    """Create diagram with metrics tracking."""
    # ... diagram creation code
    pass
```

---

## Quick Reference

### GitHub Actions

```yaml
# Quick test job
- run: pytest tests/ -v --cov=drawio_mcp

# Docker build
- uses: docker/build-push-action@v4
```

### GitLab CI

```bash
# Quick pipeline
stages:
  - test
  - deploy
```

### Jenkins

```groovy
// Quick pipeline
pipeline {
    stages {
        stage('Test') { sh 'pytest tests/' }
    }
}
```

---

## Conclusion

You now have multiple CI/CD options for your DrawIO MCP project:

- ✅ GitHub Actions - Easiest for public repos
- ✅ GitLab CI - Great for enterprise
- ✅ Jenkins - For self-hosted deployments
- ✅ CircleCI - Cloud-native option
- ✅ Docker - Container standardization
- ✅ Kubernetes - Enterprise scale

Choose based on your hosting platform and team preferences!

