
import Link from "next/link";
import LoginForm from "@/components/auth/LoginForm";

export default function LoginPage() {
  return (
    <main>
      <div className="auth-container">
        <div className="card">
          <h1 className="page-title">Login</h1>

          <p className="page-description">
            Sign in to manage your room reservations.
          </p>

          <LoginForm />

          <p className="auth-footer">
            Don&apos;t have an account?{" "}
            <Link className="text-link" href="/register">
              Register
            </Link>
          </p>
        </div>
      </div>
    </main>
  );
}
