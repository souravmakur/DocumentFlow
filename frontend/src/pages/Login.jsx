
import { useState } from "react";
import "../styles/Login.css";
import api from "../services/api";

function Login() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const [isLoading, setIsLoading] = useState(false);

    const handleLogin = async (e) => {
        e.preventDefault();

        setError("")
        setIsLoading(true);

        try {
            const response = await api.post("/auth/login", {
                email,
                password
            });

            const token = response.data.access_token;
            sessionStorage.setItem("access_token", token);
            console.log("Login successful!");
        } catch(error) {
            setError(
                error.response?.data?.detail || "Something went wrong"
            );
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="login-container">

            <section className="brand-panel">
                <div className="brand-logo">
                    DOCUMENT<span>FLOW</span>
                </div>

                <div className="brand-content">
                    <p className="brand-tagline">
                        DOCUMENT MANAGEMENT PLATFORM
                    </p>

                    <h1>
                        Every document.
                        <br />
                        Every process.
                        <br />
                        <span>One place.</span>
                    </h1>

                    <p className="brand-description">
                        Simplify document management, streamline
                        reviews and bring your entire approval
                        workflow together.
                    </p>
                </div>

                <div className="brand-footer">
                    DOCUMENTFLOW &copy; 2026
                </div>
            </section>

            <section className="login-panel">
                <div className="login-card">

                    <div className="login-header">
                        <span className="login-label">
                            WELCOME BACK
                        </span>

                        <h2>Sign in to DocumentFlow</h2>

                        <p>
                            Enter your credentials to access your account.
                        </p>
                    </div>

                    <form onSubmit={handleLogin}>

                        <div className="form-group">
                            <label>Email Address</label>

                            <input
                                type="email"
                                placeholder="name@company.com"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                required
                            />
                        </div>

                        <div className="form-group">
                            <label>Password</label>

                            <input
                                type="password"
                                placeholder="Enter your password"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                required
                            />
                        </div>
                        {error && <p className="login-error">{error}</p>}
                        <button type = "submit" disabled={isLoading}>
                            {isLoading ? "Signing in..." : "Sign In"}
                            <span>→</span>
                        </button>

                    </form>

                    <p className="login-note">
                        Secure access to your document workspace.
                    </p>

                </div>
            </section>

        </div>
    );
}

export default Login;
