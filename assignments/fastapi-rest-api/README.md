# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI by defining endpoints, handling requests, and validating structured data.

## 📝 Tasks

### 🛠️ Create API Routes

#### Description
Set up a FastAPI application and create endpoints that return simple responses.

#### Requirements
Completed program should:

- Import and initialize a `FastAPI` application.
- Provide a `GET` endpoint at `/` that returns a welcome message.
- Provide a `GET` endpoint at `/items/{item_id}` that accepts an integer item ID and returns it.

### 🛠️ Accept and Validate Request Data

#### Description
Use a Pydantic model to describe data submitted to the API.

#### Requirements
Completed program should:

- Define an item model containing a required name and an optional description.
- Create a `POST` endpoint at `/items` that accepts the model and returns the created item.
- Return an HTTP validation error when required model data is missing.

### 🛠️ Add and Update Resources

#### Description
Use an in-memory dictionary to manage items across API requests.

#### Requirements
Completed program should:

- Store created items with unique integer IDs.
- Return a created item using the item ID in the response.
- Provide a `GET` endpoint that returns all stored items.
- Return a `404` response with a clear error message when an item ID does not exist.
