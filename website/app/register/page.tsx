
import Link from "next/link";
import RegisterForm from "@/components/auth/RegisterForm";

export default function RegisterPage() {
  return (
    <main>
      <div className="auth-container">
        <div className="card">
          <h1 className="page-title">Register</h1>

          <p className="page-description">
            Create an account to book rooms.
          </p>

          <RegisterForm />

          <p className="auth-footer">
            Already have an account?{" "}
            <Link className="text-link" href="/login">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </main>
  );
}
