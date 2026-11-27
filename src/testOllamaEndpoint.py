import httpx
import unittest
from main import clientEndpoint
import json


class TestClient(unittest.TestCase):
    def test_happy_path(self):
        def handler(request: httpx.Request) -> httpx.Response:
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "http://127.0.0.1:11434/api/chat")

            body = json.loads(request.content)
            self.assertEqual(body["model"], "gemma4:e2b")
            self.assertFalse(body["stream"])
            self.assertEqual(body["messages"], [{"role":"user", "content":"hello"}])

            return httpx.Response(200, json={"message":{"role":"assistant", "content":"hi there"}})

        messages = []
        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            reply = clientEndpoint("hello", messages, client)

        self.assertEqual(reply, "hi there")
        self.assertEqual(messages, [
            {"role":"user", "content":"hello"},
            {"role":"assistant", "content":"hi there"}
        ])

    def test_not_found_path(self):
        def handler(request: httpx.Request) -> httpx.Response:
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "http://127.0.0.1:11434/api/chat")
            
            body = json.loads(request.content)
            self.assertEqual(body["model"], "gemma4:e2b")
            self.assertFalse(body["stream"])
            self.assertEqual(body["messages"], [{"role":"user", "content":"hello"}])

            return httpx.Response(404, json={"message":"not found"})


        messages = []
        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            with self.assertRaises(httpx.HTTPStatusError):
                clientEndpoint("hello", messages, client)

        self.assertEqual(messages, [])

    def test_timeout_path(self):
        def handler(request: httpx.Request) -> httpx.Response:
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "http://127.0.0.1:11434/api/chat")
                    
            body = json.loads(request.content)
            self.assertEqual(body["model"], "gemma4:e2b")
            self.assertFalse(body["stream"])
            self.assertEqual(body["messages"], [{"role":"user", "content":"hello"}])
        
            raise httpx.ConnectTimeout(message="Connection timed out",request=request)

        messages = []
        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            with self.assertRaises(httpx.ConnectTimeout):
                clientEndpoint("hello", messages, client)

        self.assertEqual(messages, [])

    def test_connection_refused_path(self):
        def handler(request: httpx.Request) -> httpx.Response:
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "http://127.0.0.1:11434/api/chat")

            body = json.loads(request.content)
            self.assertEqual(body["model"], "gemma4:e2b")
            self.assertFalse(body["stream"])
            self.assertEqual(body["messages"], [{"role":"user", "content":"hello"}])

            raise httpx.ConnectError(message="Connection refused",request=request)

        messages = []
        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            with self.assertRaises(httpx.NetworkError):
                clientEndpoint("hello", messages, client)
        
        self.assertEqual(messages, [])

    def test_malformed_path(self):
        def handler(request: httpx.Request) -> httpx.Response:
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "http://127.0.0.1:11434/api/chat")
        
            body = json.loads(request.content)
            self.assertEqual(body["model"], "gemma4:e2b")
            self.assertFalse(body["stream"])
            self.assertEqual(body["messages"], [{"role":"user", "content":"hello"}])
        
            return httpx.Response(200, text="not valid json")

        messages = []
        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            with self.assertRaises(json.JSONDecodeError):
                clientEndpoint("hello", messages, client)

        self.assertEqual(messages, [])


if __name__ == "__main__":
    unittest.main()