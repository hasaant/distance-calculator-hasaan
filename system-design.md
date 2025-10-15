# System Design Document - Delivery Distance Calculator

## Part 1: System Architecture

### 1. Architecture Design

**API Structure:**
I will use a modular monolith architecture for the MVP because:
- It's faster to build and deploy initially
- Easier to debug and monitor
- Can be split into microservices later as we scale
- Lower operational complexity for a small team

**Database Selection:**
- **Primary Database:** PostgreSQL
  - Why: ACID compliance ensures data integrity
  - PostGIS extension for geospatial queries
  - Mature ecosystem and excellent documentation
- **Cache Layer:** Redis
  - Why: Fast in-memory storage for frequently accessed data
  - Built-in TTL for automatic cache expiration

**Scalability Considerations for 100x Growth:**
1. **Horizontal Scaling:** Deploy multiple API instances behind a load balancer (AWS ALB or Nginx)
2. **Database Optimization:** 
   - Read replicas for query distribution
   - Connection pooling to handle more concurrent connections
   - Partitioning for historical data
3. **Caching Strategy:**
   - Cache geocoding results (24-hour TTL)
   - Cache frequently queried routes
4. **CDN:** CloudFlare for static asset delivery
5. **Message Queue:** RabbitMQ for async processing of batch requests

### 2. Development Workflow & CI/CD

**Git Branching Strategy:**
- Git Flow model:
  - `main` branch for production
  - `develop` branch for integration
  - Feature branches: `feature/distance-calculator`
  - Hotfix branches: `hotfix/api-error`

**Testing & Deployment Pipeline:**
```yaml

**Tools:**
- GitHub Actions for CI/CD
- Docker for containerization
- Render.com for hosting (free tier for MVP)

### 3. Security & Performance

**Security Measures:**
1. **Input Validation:** 
   - Sanitize all user inputs
   - Prevent SQL injection via parameterized queries
   - Regex validation for address formats
2. **Rate Limiting:** 
   - 10 requests/minute per IP
   - Implemented via Redis
3. **Authentication:** 
   - JWT tokens for future user features
   - HTTPS only in production
4. **Secrets Management:** 
   - Environment variables
   - Never commit API keys
5. **CORS Policy:** 
   - Restrict to known frontend domains

**Performance Optimization:**
1. **Application Level:**
   - Async/await for non-blocking I/O
   - Connection pooling
   - Lazy loading
2. **Monitoring:**
   - Response time tracking
   - Error rate monitoring
   - APM with Datadog or New Relic
3. **Database:**
   - Indexes on frequently queried columns
   - Query optimization
   - Prepared statements

### 4. Bonus: AI-Powered Address Correction

**Approach:**
1. **Fuzzy Matching Layer:**
   - Levenshtein distance algorithm for typo correction
   - Common abbreviation expansion (St → Street, Ave → Avenue)

2. **Machine Learning Model:**
   - Fine-tune a BERT model on address data
   - Training data from OpenStreetMap
   - Confidence threshold for accepting corrections

3. **Implementation Pipeline:**

4. **Feedback Loop:**
   - Store user confirmations/rejections
   - Retrain model weekly with new data
   - A/B testing for model improvements

**Technology Stack:**
- Hugging Face Transformers for NLP
- scikit-learn for fuzzy matching
- TensorFlow for model training
- Redis for caching predictions