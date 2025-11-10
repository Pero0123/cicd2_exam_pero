def test_create_customer(client):
    r = client.post("/api/customers", json= {"id":"10","name": "pero" "email":"test@tesst.com", "customer_since": "2015", })
    assert r.status_code == 201

def test_get_customers(client):
    r = client.get("/api/customers")
    assert r.status_code == 200

