# Life Design Dashboard – Flask Microservice

This project implements a Python-based microservice that powers a **Life Design Dashboard**.  
It allows users to log goal-oriented activities and provides productivity insights through REST APIs.

---

## 🧠 Features

- Log user activities (Learning, Health, etc.)
- View dashboard summaries per goal
- Generate productivity insights:
  - Consistency Index
  - Weekly Wellness Warning
  - Growth Recommendations

---

## 🛠 Tech Stack

- Python
- Flask
- Pydantic (data validation)
- In-memory data store (repository pattern)

---

## 🚀 How to Run the Server

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt





### 📄 Technical Rationale – Data Interpretation Logic

The data interpretation logic is isolated within a dedicated **InsightService** layer, separate from API routing and data persistence. This ensures that business rules such as consistency scoring, wellness thresholds, and recommendation generation remain independent of HTTP concerns and storage mechanisms. By operating on aggregated activity data provided through the repository interface, the service layer maintains clean boundaries and improves testability and maintainability.

To ensure efficiency as the number of user logs grows, the system minimizes repeated scans and avoids unnecessary computations by aggregating only relevant attributes (dates, activity types, and values). The repository abstraction allows future optimization strategies—such as database-level aggregation, indexing, or caching—to be introduced without modifying the insight logic. This design supports horizontal scalability while keeping the interpretation layer simple, deterministic, and extensible.

---