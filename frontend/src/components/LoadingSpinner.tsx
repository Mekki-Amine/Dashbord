import React from 'react';

const LoadingSpinner: React.FC<{ size?: 'sm' | 'md' | 'lg'; message?: string }> = ({ 
  size = 'md',
  message 
}) => {
  const sizeClasses = {
    sm: 'w-6 h-6',
    md: 'w-16 h-16',
    lg: 'w-24 h-24'
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gradient-to-br from-indigo-600 via-purple-600 to-pink-600 relative overflow-hidden">
      {/* Animated background */}
      <div className="absolute inset-0">
        <div className="absolute top-1/4 left-1/4 w-72 h-72 bg-white/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-white/10 rounded-full blur-3xl animate-pulse" style={{ animationDelay: '1s' }}></div>
      </div>
      
      <div className="relative z-10">
        <div className="relative">
          <div
            className={`${sizeClasses[size]} border-4 border-white/20 border-t-white rounded-full animate-spin shadow-2xl`}
          />
          <div className="absolute inset-0 flex items-center justify-center">
            <div className={`${size === 'md' ? 'w-8 h-8' : size === 'lg' ? 'w-12 h-12' : 'w-4 h-4'} bg-gradient-to-br from-indigo-400 to-purple-400 rounded-full animate-pulse`}></div>
          </div>
        </div>
        {message && (
          <p className="mt-6 text-white text-xl font-semibold animate-pulse">{message}</p>
        )}
      </div>
    </div>
  );
};

export default LoadingSpinner;


