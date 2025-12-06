import React from 'react';
import { useAuth } from '../context/AuthContext';

const Header: React.FC = () => {
    const { username } = useAuth();

    return (
        <header className="bg-white/95 backdrop-blur-lg shadow-lg border-b border-gray-200 sticky top-0 z-50 w-full flex-shrink-0">
            <div className="flex items-center justify-between px-4 py-2 h-14">
                <div className="flex items-center space-x-4">
                    <div className="w-12 h-12 bg-gradient-to-br from-gray-200 to-gray-300 rounded-xl flex items-center justify-center shadow-lg border border-gray-300">
                        <span className="text-gray-900 font-bold text-xl">B</span>
                    </div>
                    <div>
                        <h1 className="text-2xl font-bold text-gray-900">BeeCoders</h1>
                        <p className="text-xs text-gray-500">Dashboard Analytics</p>
                    </div>
                </div>
                <div className="flex items-center space-x-4">
                    <div className="text-right hidden sm:block">
                        <p className="text-sm font-semibold text-gray-900">{username || 'Utilisateur'}</p>
                        <p className="text-xs text-gray-500 flex items-center">
                            <span className="w-2 h-2 bg-green-500 rounded-full mr-2 animate-pulse"></span>
                            En ligne
                        </p>
                    </div>
                    <div className="w-12 h-12 bg-gradient-to-br from-gray-200 to-gray-300 rounded-full flex items-center justify-center shadow-lg ring-2 ring-gray-300 ring-offset-2 ring-offset-white hover:scale-110 transition-transform cursor-pointer border border-gray-300">
                        <span className="text-gray-900 font-bold text-lg">
                            {(username || 'U')[0].toUpperCase()}
                        </span>
                    </div>
                </div>
            </div>
        </header>   
    );
};

export default Header;