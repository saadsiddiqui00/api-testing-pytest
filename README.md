# API Testing with Python and pytest

[![API Tests](https://github.com/saadsiddiqui00/api-testing-pytest/actions/workflows/api-tests.yml/badge.svg)](https://github.com/saadsiddiqui00/api-testing-pytest/actions/workflows/api-tests.yml)

Automated tests for a REST API ([JSONPlaceholder](https://jsonplaceholder.typicode.com)), written in Python with `pytest` and `requests`. The tests run on every push with GitHub Actions and produce an HTML report.

## What is tested

| Area | Checks |
|------|--------|
| Posts | get all, get one (parametrized IDs), filter by user, create (POST), update (PUT), partial update (PATCH), delete |
| Negative cases | IDs that don't exist return 404, unknown endpoint returns 404 |
| Users | number of users, unique IDs, valid email format, posts of one user |
| Comments | comments of a post, nested route and query filter give the same result |
| Response | status codes, `Content-Type` header, JSON schema of every object, response time under 2 s |

20 test cases in total. The most important ones are marked `smoke`.

## Tools

- Python 3.12, pytest (fixtures, parametrize, markers)
- requests (with a small reusable `ApiClient` class)
- jsonschema for response structure checks
- pytest-html for the test report
- GitHub Actions for CI

## Project structure

```
api/
  client.py              # ApiClient: base URL, headers, timeout in one place
tests/
  conftest.py            # shared fixtures (client, test data)
  schemas.py             # JSON schemas for posts, users, comments
  test_posts.py
  test_users_and_comments.py
pytest.ini
requirements.txt
.github/workflows/api-tests.yml
```

## Run locally

```bash
pip install -r requirements.txt
pytest                      # all tests
pytest -m smoke             # only smoke tests
pytest --html=report.html --self-contained-html   # with HTML report
```

The base URL can be changed with the `API_BASE_URL` environment variable, for example to run the same tests against a staging server.

## Note

JSONPlaceholder is a fake API: POST, PUT, PATCH and DELETE requests return realistic responses but don't change any data on the server. That's why the tests check the response of each request, not data saved between requests.
