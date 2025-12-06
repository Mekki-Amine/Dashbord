import React from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Sidebar: React.FC = () => {
    const location = useLocation();
    const navigate = useNavigate();
    const { logout } = useAuth();

    const handleSignOut = async () => {
        await logout();
        navigate('/');
    };

    const isActive = (path: string) => {
        return location.pathname === path;
    };

    const navItemClass = (path: string) => {
        const baseClass = "flex items-center px-4 py-3 rounded-xl transition-all duration-200 font-medium";
        return isActive(path)
            ? `${baseClass} bg-gradient-to-r from-gray-200 to-gray-300 text-gray-900 shadow-lg transform scale-105 border border-gray-400`
            : `${baseClass} text-gray-600 hover:bg-gray-100 hover:text-gray-900 hover:translate-x-1`;
    };

    return (
        <nav className="w-64 bg-gradient-to-b from-white via-gray-50 to-white text-gray-900 p-4 flex flex-col h-full shadow-2xl flex-shrink-0 overflow-y-auto border-r border-gray-200">
            <ul className="flex-1 space-y-2">
                <li>
                    <Link to="/dashboard" className={navItemClass('/dashboard')}>
                        <svg className="w-6 h-6 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                        </svg>
                        <span className="font-medium">Dashboard</span>
                    </Link>
                </li>
                <li>
                    <Link to="/prediction" className={navItemClass('/prediction')}>
                        <svg className="w-6 h-6 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                        </svg>
                        <span className="font-medium">Prédiction</span>
                    </Link>
                </li>
            </ul>
            
            <div className="mt-auto pt-6 border-t border-gray-200">
                <button
                    onClick={handleSignOut}
                    className="w-full flex items-center px-4 py-3 rounded-xl text-gray-600 hover:bg-gradient-to-r hover:from-gray-200 hover:to-gray-300 hover:text-gray-900 transition-all duration-200 group border border-gray-300 hover:border-gray-400"
                >
                    <svg className="w-6 h-6 mr-3 group-hover:rotate-12 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                    </svg>
                    <span className="font-medium">Déconnexion</span>
                </button>
            </div>
        </nav>
    );
};

export default Sidebar;
