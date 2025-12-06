import React from 'react';
import Header from './Header';
import Sidebar from './Sidebar';

const Dashboard: React.FC = () => {
    return (
        <div className="dashboard-container bg-gradient-to-br from-white via-gray-50 to-gray-100 h-screen w-full fixed inset-0">
            <Header />
            <div className="flex flex-1 overflow-hidden w-full min-h-0">
                <Sidebar />
                <main className="flex-1 p-0 overflow-hidden bg-gradient-to-br from-white via-gray-50 to-gray-100 w-full">
                    <div className="w-full h-full flex flex-col">
                        <div className="mb-0 fade-in flex-shrink-0 px-1 pt-0.5 hidden">
                            <h1 className="text-sm font-bold text-gray-900 mb-0">
                                Tableau de Bord
                            </h1>
                        </div>
                        <div className="modern-card fade-in flex-1 flex flex-col min-h-0 p-0 bg-white border-0 border-gray-200 m-0" style={{ animationDelay: '0.1s' }}>
                            <div className="mb-0 flex-shrink-0 px-2 pt-1 hidden">
                                <h2 className="text-xs font-semibold text-white mb-0">
                                    Dashboard Power BI
                                </h2>
                                <p className="text-xs text-gray-400 hidden">
                                    Analyse complète de vos données financières
                                </p>
                            </div>
                            <div className="flex-1 w-full rounded-none overflow-hidden shadow-lg min-h-0">
                                <iframe
                                    title="Finance Dashboard"
                                    className="w-full h-full border-0"
                                    src="https://app.powerbi.com/view?r=eyJrIjoiN2Y0ZjhiYTUtMGFlOC00YzQ5LTlkNjItNTNkNDliZGQyNGRiIiwidCI6ImRiZDY2NjRkLTRlYjktNDZlYi05OWQ4LTVjNDNiYTE1M2M2MSIsImMiOjl9"
                                    frameBorder="0"
                                    allowFullScreen={true}
                                />
                            </div>
                        </div>
                    </div>
                </main>
            </div>
        </div>
    );
};

export default Dashboard;