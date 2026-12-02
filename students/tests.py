from django.test import TestCase

# TODO 6 (E3): adăugați un test pentru /api/health/ care verifică
    # atât codul HTTP 200, cât și conținutul JSON cerut în enunț.

class StudentsApiTests(TestCase):
    def test_list_returns_json(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("items", response.json())

    def test_health_returns_ok(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_student_detail_found(self):
        response = self.client.get("/api/students/2/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"id": 2, "name": "Radu Ionescu", "year": 3},
        )

    def test_student_detail_not_found(self):
        response = self.client.get("/api/students/999/")
        self.assertEqual(response.status_code, 404)

    def test_student_list_post_not_allowed(self):
        response = self.client.post("/api/students/")
        self.assertEqual(response.status_code, 405)
