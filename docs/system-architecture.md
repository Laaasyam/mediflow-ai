
# MediFlow AI — System Architecture

## Architecture Overview

MediFlow AI uses a modular full-stack architecture
that separates the user interface, application logic,
and data processing components.

## Architecture Diagram

```mermaid
flowchart TD
    A[Hospital Operations User] --> B[React Frontend]
    B <--> C[FastAPI Backend]
    C --> D[Analytics Engine]
    C --> E[Forecasting Engine]
    C --> F[Scenario Simulation Engine]
    D --> G[Synthetic Hospital Dataset]
    E --> G
    F --> G
```

## Frontend Layer

Technologies:

- React
- Vite
- Recharts
- Lucide React

Responsibilities:

- Dashboard interface
- Data visualization
- User interactions
- Scenario input controls
- API communication

## Backend Layer

Technologies:

- Python
- FastAPI
- Uvicorn

Responsibilities:

- API endpoints
- Business logic
- Data validation
- Analytics processing
- Forecasting calculations
- Scenario simulation

## Data Processing Layer

Technologies:

- Pandas
- NumPy

Responsibilities:

- Data cleaning
- KPI calculations
- Statistical analysis
- Data aggregation
- Forecasting preparation

## Data Storage

Initial implementation:

- Synthetic CSV datasets
- Structured JSON responses

Future consideration:

- Relational database
- SQL-based analytics

## API Design

| Endpoint | Purpose | Status |
| --- | --- | --- |
| GET / | Project information | Implemented |
| GET /api/health | Service health check | Implemented |
| GET /api/dashboard | Dashboard metrics | Planned |
| GET /api/departments | Department analytics | Planned |
| GET /api/forecast | Demand forecasting | Planned |
| POST /api/scenarios | Scenario simulation | Planned |

## Security and Privacy

- No real patient data
- Environment variables for sensitive configuration
- Input validation
- Restricted cross-origin access
- Dependency management
- Git exclusion of local environments and secrets

## Deployment Strategy

Planned:

- Frontend: Vercel
- Backend: Render or equivalent cloud service
- Database: To be determined

## Current Limitations

The frontend and backend environments are operational.
Analytics, forecasting, simulation, and data integration
components remain under development.
