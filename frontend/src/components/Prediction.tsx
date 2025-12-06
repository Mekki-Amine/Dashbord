import React, { useState } from 'react';
import Header from './Header';
import Sidebar from './Sidebar';
import ErrorMessage from './ErrorMessage';
import LoadingSpinner from './LoadingSpinner';
import api from '../services/api';
import { PredictionRequest, PredictionResponse } from '../types';

const Prediction: React.FC = () => {
    const [tva, setTva] = useState('');
    const [result, setResult] = useState<number | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [loading, setLoading] = useState(false);

    const validateInput = (value: string): boolean => {
        const numValue = parseFloat(value);
        if (isNaN(numValue)) {
            setError('Veuillez entrer un nombre valide.');
            return false;
        }
        if (numValue < 0) {
            setError('La valeur TVA ne peut pas être négative.');
            return false;
        }
        if (numValue > 1000000) {
            setError('La valeur TVA est trop élevée.');
            return false;
        }
        return true;
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError(null);
        setResult(null);

        if (!validateInput(tva)) {
            return;
        }

        setLoading(true);

        try {
            const response = await api.post<PredictionResponse>('/api/predict', {
                tva: parseFloat(tva),
            } as PredictionRequest);

            if (response.data.success) {
                setResult(response.data.prediction);
            } else {
                setError(response.data.message || 'Erreur lors de la prédiction.');
            }
        } catch (err: any) {
            console.error('❌ Prediction error:', err);
            // Si c'est une erreur 401, c'est un problème d'authentification
            if (err?.status === 401) {
                setError('Authentification requise. Veuillez vous reconnecter. Le serveur doit être redémarré pour que l\'authentification fonctionne.');
            } else {
                setError(err?.message || 'Erreur lors de la prédiction. Veuillez réessayer.');
            }
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="dashboard-container bg-gradient-to-br from-white via-gray-50 to-gray-100 h-screen w-full fixed inset-0">
            <Header />
            <div className="flex flex-1 overflow-hidden w-full min-h-0">
                <Sidebar />
                <main className="flex-1 p-1 overflow-y-auto bg-gradient-to-br from-white via-gray-50 to-gray-100 w-full">
                    <div className="w-full max-w-full mx-auto h-full flex flex-col">
                        <div className="mb-1 fade-in flex-shrink-0 hidden">
                            <h1 className="text-sm font-bold text-gray-900 mb-0">
                                Prédiction du Recouvrement
                            </h1>
                        </div>
                        <div className="flex-1 overflow-y-auto">
                        
                        {error && (
                            <div className="mb-2 fade-in">
                                <ErrorMessage 
                                    message={error} 
                                    onDismiss={() => setError(null)} 
                                />
                            </div>
                        )}

                        <div className="modern-card fade-in mb-1 bg-white border border-gray-200 p-2" style={{ animationDelay: '0.1s' }}>
                            <div className="mb-2">
                                <h2 className="text-base font-semibold text-gray-900 mb-0.5">
                                    Saisissez les données
                                </h2>
                                <p className="text-xs text-gray-500 hidden">
                                    Entrez la valeur TVA pour obtenir une prédiction
                                </p>
                            </div>
                            
                            <form onSubmit={handleSubmit} className="space-y-3">
                                <div>
                                    <label htmlFor="tva" className="block text-xs font-semibold text-gray-700 mb-1.5">
                                        Valeur TVA (TND)
                                    </label>
                                    <div className="relative">
                                        <input
                                            type="number"
                                            id="tva"
                                            value={tva}
                                            onChange={(e) => {
                                                setTva(e.target.value);
                                                setError(null);
                                                setResult(null);
                                            }}
                                            required
                                            min="0"
                                            step="0.01"
                                            className="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-400 focus:border-gray-400 transition-all bg-white text-gray-900 font-medium text-base disabled:bg-gray-100 disabled:cursor-not-allowed placeholder-gray-400"
                                            placeholder="0.00"
                                            disabled={loading}
                                        />
                                        <div className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-500 font-semibold text-sm">
                                            TND
                                        </div>
                                    </div>
                                    <p className="mt-1 text-xs text-gray-500 flex items-center hidden">
                                        <svg className="w-3 h-3 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                                        </svg>
                                        Entrez une valeur numérique positive
                                    </p>
                                </div>
                                
                                <button
                                    type="submit"
                                    disabled={loading || !tva}
                                    className="w-full bg-gradient-to-r from-gray-600 via-gray-500 to-gray-600 text-white py-3 px-4 rounded-lg font-bold text-base shadow-lg hover:shadow-xl hover:from-gray-500 hover:via-gray-400 hover:to-gray-500 transform hover:scale-[1.02] focus:outline-none focus:ring-4 focus:ring-gray-400 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none transition-all duration-200 relative overflow-hidden group border border-gray-500"
                                >
                                    <span className="relative z-10 flex items-center justify-center">
                                        {loading ? (
                                            <>
                                                <svg className="animate-spin -ml-1 mr-3 h-6 w-6 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                                                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                                                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                                </svg>
                                                Calcul en cours...
                                            </>
                                        ) : (
                                            <>
                                                <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                                                </svg>
                                                Prédire le Recouvrement
                                            </>
                                        )}
                                    </span>
                                    <div className="absolute inset-0 bg-gradient-to-r from-white/0 via-white/20 to-white/0 transform -skew-x-12 -translate-x-full group-hover:translate-x-full transition-transform duration-1000"></div>
                                </button>
                            </form>
                        </div>

                        {result !== null && (
                            <div className="modern-card fade-in bg-gradient-to-br from-white via-gray-50 to-white border-2 border-gray-300 p-3" style={{ animationDelay: '0.2s' }}>
                                <div className="flex items-center mb-3">
                                    <div className="w-10 h-10 bg-gradient-to-br from-gray-500 to-gray-600 rounded-lg flex items-center justify-center shadow-lg mr-3 border border-gray-400">
                                        <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                                        </svg>
                                    </div>
                                    <div>
                                        <h2 className="text-lg font-bold text-gray-900">Résultat de la Prédiction</h2>
                                        <p className="text-xs text-gray-500">Prédiction générée avec succès</p>
                                    </div>
                                </div>
                                
                                <div className="bg-gray-50/80 backdrop-blur-sm rounded-lg p-4 mb-3 border border-gray-200">
                                    <div className="text-3xl font-bold text-gray-900 mb-2">
                                        {result.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} TND
                                    </div>
                                    <div className="h-1 bg-gradient-to-r from-gray-400 to-gray-500 rounded-full mb-2"></div>
                                    <p className="text-gray-700 text-sm leading-relaxed">
                                        Pour une TVA de <strong className="text-gray-900">{parseFloat(tva).toLocaleString('fr-FR')} TND</strong>, 
                                        le recouvrement prévu est de <strong className="text-gray-800">{result.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} TND</strong>.
                                    </p>
                                </div>
                                
                                <div className="flex items-center text-xs text-gray-500">
                                    <svg className="w-3 h-3 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                                    </svg>
                                    Prédiction basée sur un modèle d'apprentissage automatique
                                </div>
                            </div>
                        )}
                        </div>
                    </div>
                </main>
            </div>
        </div>
    );
};

export default Prediction;