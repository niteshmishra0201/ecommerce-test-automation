import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users():
    # Send GET request
    response = requests.get(f"{BASE_URL}/users")
    
    # Verify status code is 200
    assert response.status_code == 200
    
    # Verify response is a list
    data = response.json()
    assert isinstance(data, list)
    
    # Verify list is not empty
    assert len(data) > 0
    
    # Verify first user has required fields
    first_user = data[0]
    assert "id" in first_user
    assert "name" in first_user
    assert "email" in first_user

def test_create_post():
    # Data to send
    payload = {
        "title": "Test Post",
        "body": "This is a test",
        "userId": 1
    }
    
    # Send POST request
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    
    # Verify status code is 201
    assert response.status_code == 201
    
    # Verify response contains our data
    data = response.json()
    assert data["title"] == "Test Post"
    assert data["body"] == "This is a test"
    assert data["userId"] == 1
    assert "id" in data

def test_delete_post():
    # Send DELETE request
    response = requests.delete(f"{BASE_URL}/posts/1")
    
    # Verify status code is 200
    assert response.status_code == 200