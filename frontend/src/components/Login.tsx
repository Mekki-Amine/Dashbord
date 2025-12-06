import React, { useState, useEffect } from 'react';
import { gsap } from 'gsap';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import ErrorMessage from './ErrorMessage';
import LoadingSpinner from './LoadingSpinner';
import './Login.css';

const Login: React.FC = () => {
    useEffect(() => {
        gsap.fromTo(
            ".login-card",
            { opacity: 0, scale: 0.8 },
            { opacity: 1, scale: 1, duration: 1, ease: "power3.out" }
        );
        gsap.fromTo(
            ".form-field",
            { y: 30, opacity: 0 },
            { y: 0, opacity: 1, duration: 1, stagger: 0.2, ease: "power3.out" }
        );
    }, []);

    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState<string | null>(null);
    const [loading, setLoading] = useState(false);
    const navigate = useNavigate();
    const { login, isAuthenticated } = useAuth();

    // Redirect if already authenticated
    useEffect(() => {
        if (isAuthenticated) {
            navigate('/dashboard');
        }
    }, [isAuthenticated, navigate]);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError(null);
        setLoading(true);

        try {
            const result = await login({ username, password });
            if (result.success) {
                navigate('/dashboard');
                // Play welcome sound
                try {
                    const audio = new Audio('/sounds/Welcome.mp3');
                    audio.play().catch(() => {
                        // Ignore audio play errors
                    });
                } catch (audioError) {
                    // Ignore audio errors
                }
            } else {
                setError(result.error || 'Nom d\'utilisateur ou mot de passe incorrect.');
            }
        } catch (err: any) {
            setError(err?.message || 'Erreur lors de la connexion. Veuillez réessayer.');
        } finally {
            setLoading(false);
        }
    };

    if (isAuthenticated) {
        return null; // Will redirect via useEffect
    }

    return (
        <div className="login-container">
            <div className="login-card">
                <h2 className="login-title">Bienvenue</h2>
                <p className="login-subtitle">Connectez-vous à votre compte</p>
                
                {error && (
                    <ErrorMessage 
                        message={error} 
                        onDismiss={() => setError(null)} 
                    />
                )}
                
                <form onSubmit={handleSubmit} className="login-form">
                    <div className="form-field">
                        <label htmlFor="email" className="form-label">
                            Email
                        </label>
                        <input
                            type="email"
                            id="email"
                            value={username}
                            onChange={(e) => {
                                setUsername(e.target.value);
                                setError(null);
                            }}
                            required
                            className="form-input"
                            placeholder="Entrez votre email"
                            disabled={loading}
                            autoComplete="username"
                        />
                    </div>
                    <div className="form-field">
                        <label htmlFor="password" className="form-label">
                            Mot de passe
                        </label>
                        <input
                            type="password"
                            id="password"
                            value={password}
                            onChange={(e) => {
                                setPassword(e.target.value);
                                setError(null);
                            }}
                            required
                            className="form-input"
                            placeholder="Entrez votre mot de passe"
                            disabled={loading}
                            autoComplete="current-password"
                        />
                    </div>
                    <button 
                        type="submit" 
                        className="login-button"
                        disabled={loading}
                    >
                        {loading ? 'Connexion...' : 'Connexion'}
                    </button>
                </form>
            </div>
        </div>
    );
};

export default Login;
