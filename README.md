
# Season Colour Palette Finder
https://ahlaamali.github.io/Seasonal-Colour-Analysis/

A full stack colour analysis app that helps users determine how well a clothing item aligns with their chosen seasonal colour palette. 

Users choose a palette then upload a picture of a garment and see if it aligns with it. If it does, they are then provided with AI generated recommendations for complementary colours combinations.


This project helped me develop experience with full stack development, image processing, machine learning, REST API, AI integration, Docker, debugging and cloud deployment.

## Tech Stack

**Frontend:** React, JavaScript, CSS

**Backend:** Python, FastAPI, Pydantic

**Image Processing & Machine Learning:** Pillow (PIL), NumPy,scikit-learn,  K-Means Clustering

**AI Integration:** Google Gemini API, google-genai SDK

**Cloud & Deployment:** AWS Lambda, Amazon API Gateway, Amazon ECR, Docker, GitHub Actions, GitHub Pages

## System Design

```mermaid
flowchart TD
    A[User] --> B[React Frontend - GitHub Pages]
    B <-->|HTTPS REST API| C[Amazon API Gateway]
    C <--> D[AWS Lambda - FastAPI]
    E[Amazon ECR] -.->|Docker Container Image| D
    D --> F[Image Processing and Colour Scoring]
    D <--> G[Google Gemini API]
```

## Image Pipeline Process
    1. Receive the uploaded image.
    2. Correct image orientation and convert to RGB.
    3. Resize the image.
    4. Apply white-balance calculations.
    5. Extract colour clusters.
    6. Score the extracted colours against the selected season.
    7. Return the analysis result.

## Lessons Learned

**Understanding frontend and backend communication.** Learning how frontend and backend applications communicate, structure API requests and responses, and exchange information. 

**Learning AWS and cloud deployment.** Getting familiar with AWS services, cloud hosting and the differences between local development and production environments.

**Troubleshooting HTTP errors and debugging.** Identifying failed requests, interpreting HTTP error responses and resolving issues related to API communication, CORS configuration and Python imports. 


## Screenshots
<p align="center">
  <img height="300" width="150" src="https://github.com/user-attachments/assets/bc2355bd-7136-4dcc-b324-646e4cec3e60" />
  <img height="300" width="660" src="https://github.com/user-attachments/assets/c4990ea4-0e70-4dc6-ab38-466339518244" />
</p>
