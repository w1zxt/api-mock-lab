from app import resolve
def test_routes():
    r={"GET /items":{"status":200,"body":[1]}}
    assert resolve(r,"GET","/items?q=1")== (200,[1])
    assert resolve(r,"POST","/items")[0]==404
