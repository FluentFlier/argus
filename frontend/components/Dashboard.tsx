"use client";

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Activity, Shield, Globe, FileText, Search, Play, CheckCircle } from 'lucide-react';
import { analyzeProject, AnalysisResponse } from '../lib/api';

export default function Dashboard() {
    const [topic, setTopic] = useState('Space Policy');
    const [loading, setLoading] = useState(false);
    const [data, setData] = useState<AnalysisResponse | null>(null);

    const handleAnalyze = async () => {
        setLoading(true);
        try {
            const result = await analyzeProject(topic);
            setData(result);
        } catch (error) {
            console.error(error);
            alert("Analysis failed. Ensure backend is running.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-slate-950 text-slate-100 font-sans selection:bg-cyan-500/30">
            {/* Navbar */}
            <nav className="border-b border-slate-800 bg-slate-900/50 backdrop-blur-md sticky top-0 z-50">
                <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
                    <div className="flex items-center gap-3">
                        <Shield className="w-6 h-6 text-cyan-400" />
                        <span className="font-bold text-lg tracking-wide">ARGUS <span className="text-cyan-400">INTELLIGENCE</span></span>
                    </div>
                    <div className="flex items-center gap-4 text-sm text-slate-400">
                        <div className="flex items-center gap-2">
                            <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
                            <span>System Online</span>
                        </div>
                    </div>
                </div>
            </nav>

            <main className="max-w-7xl mx-auto px-6 py-8">
                {/* Controls */}
                <section className="mb-10">
                    <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 ring-1 ring-white/5 shadow-2xl">
                        <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                            <Search className="w-5 h-5 text-cyan-400" />
                            Mission Parameters
                        </h2>
                        <div className="flex gap-4">
                            <input
                                type="text"
                                value={topic}
                                onChange={(e) => setTopic(e.target.value)}
                                className="flex-1 bg-slate-950 border border-slate-700 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-cyan-500/50 transition-all placeholder:text-slate-600"
                                placeholder="Enter policy topic or mission name..."
                            />
                            <button
                                onClick={handleAnalyze}
                                disabled={loading}
                                className="bg-cyan-600 hover:bg-cyan-500 text-white px-8 py-3 rounded-lg font-medium transition-all flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed shadow-[0_0_20px_rgba(8,145,178,0.3)]"
                            >
                                {loading ? <Activity className="w-5 h-5 animate-spin" /> : <Play className="w-5 h-5" />}
                                {loading ? 'ANALYZING AGENTS...' : 'INITIATE SCAN'}
                            </button>
                        </div>
                    </div>
                </section>

                {/* Results Grid */}
                {data && (
                    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">

                        {/* CMI Score Panel */}
                        <motion.div
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            className="lg:col-span-1"
                        >
                            <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 h-full relative overflow-hidden group">
                                <div className="absolute inset-0 bg-gradient-to-br from-cyan-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />
                                <h3 className="text-slate-400 text-sm font-medium mb-2 uppercase tracking-wider">CMI-lite Match Score</h3>
                                <div className="flex items-end gap-2 mb-4">
                                    <span className="text-6xl font-bold text-white tracking-tighter">
                                        {data.match_score.toFixed(0)}
                                    </span>
                                    <span className="text-xl text-slate-500 mb-2">/100</span>
                                </div>
                                <div className="w-full bg-slate-800 h-2 rounded-full overflow-hidden">
                                    <motion.div
                                        initial={{ width: 0 }}
                                        animate={{ width: `${data.match_score}%` }}
                                        className="h-full bg-gradient-to-r from-cyan-600 to-emerald-400"
                                    />
                                </div>

                                <div className="mt-6 space-y-3">
                                    <h4 className="text-sm font-medium text-slate-300">Extracted Features</h4>
                                    <div className="space-y-2">
                                        {Object.entries(data.features).map(([key, val]) => (
                                            <div key={key} className="flex justify-between text-sm py-2 border-b border-slate-800">
                                                <span className="text-slate-500 capitalize">{key.replace(/_/g, ' ')}</span>
                                                <span className="text-slate-200 font-mono">{String(val)}</span>
                                            </div>
                                        ))}
                                    </div>
                                </div>
                            </div>
                        </motion.div>

                        {/* AD-8 Evidence Panel */}
                        <motion.div
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: 0.1 }}
                            className="lg:col-span-2"
                        >
                            <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 h-full">
                                <h3 className="text-xl font-semibold mb-6 flex items-center gap-2">
                                    <FileText className="w-5 h-5 text-purple-400" />
                                    AD-8 Policy Evidence
                                </h3>
                                <div className="space-y-4 max-h-[400px] overflow-y-auto pr-2 custom-scrollbar">
                                    {data.ad8_evidence.length > 0 ? (
                                        data.ad8_evidence.map((item, idx) => (
                                            <div key={idx} className="bg-slate-950 p-4 rounded-lg border border-slate-800 hover:border-slate-700 transition-colors">
                                                <div className="flex justify-between items-start mb-2">
                                                    <span className="px-2 py-1 bg-purple-500/10 text-purple-400 text-xs rounded border border-purple-500/20 font-medium">
                                                        {item.Hook}
                                                    </span>
                                                    <span className="text-slate-600 text-xs">Page {item.Citation}</span>
                                                </div>
                                                <p className="text-slate-300 text-sm leading-relaxed">"{item.Quote}"</p>
                                            </div>
                                        ))
                                    ) : (
                                        <div className="text-center py-10 text-slate-500 italic">
                                            No specific AD-8 markers identified in recent scan.
                                        </div>
                                    )}
                                </div>
                            </div>
                        </motion.div>

                        {/* NFI Scout Report */}
                        <motion.div
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: 0.2 }}
                            className="lg:col-span-3"
                        >
                            <div className="bg-slate-900 border border-slate-800 rounded-xl p-6">
                                <h3 className="text-xl font-semibold mb-6 flex items-center gap-2">
                                    <Globe className="w-5 h-5 text-amber-400" />
                                    NFI-lite Narrative Intelligence
                                </h3>
                                <div className="grid md:grid-cols-2 gap-8">
                                    <div>
                                        <div className="mb-4">
                                            <span className="text-slate-500 text-sm">Overall Sentiment Polarity</span>
                                            <div className="flex items-center gap-4 mt-1">
                                                <div className="flex-1 h-3 bg-slate-800 rounded-full overflow-hidden relative">
                                                    <div className="absolute left-1/2 top-0 bottom-0 w-0.5 bg-slate-600" /> {/* Center marker */}
                                                    <motion.div
                                                        initial={{ width: '50%' }}
                                                        animate={{
                                                            width: '4px',
                                                            left: `${(data.scout_report.overall_sentiment || 0 + 1) / 2 * 100}%`
                                                        }}
                                                        className="absolute top-0 bottom-0 w-2 bg-amber-400 rounded-full -ml-1 shadow-[0_0_10px_rgba(251,191,36,0.5)]"
                                                    />
                                                </div>
                                                <span className="text-amber-400 font-mono font-bold w-12 text-right">
                                                    {(data.scout_report.overall_sentiment || 0).toFixed(2)}
                                                </span>
                                            </div>
                                            <div className="flex justify-between text-xs text-slate-600 mt-1">
                                                <span>Negative (-1.0)</span>
                                                <span>Neutral</span>
                                                <span>Positive (+1.0)</span>
                                            </div>
                                        </div>
                                    </div>

                                    <div>
                                        <h4 className="text-sm font-medium text-slate-400 mb-3">Detected Sources</h4>
                                        <ul className="space-y-3">
                                            {data.scout_report.articles?.map((art, idx) => (
                                                <li key={idx} className="flex items-start gap-3 group">
                                                    <CheckCircle className="w-4 h-4 text-emerald-500 mt-0.5 shrink-0" />
                                                    <div>
                                                        <a href={art.url} target="_blank" rel="noreferrer" className="text-sm text-cyan-400 hover:text-cyan-300 underline decoration-cyan-500/30 hover:decoration-cyan-300 transition-all block line-clamp-1">
                                                            {art.title}
                                                        </a>
                                                        <span className="text-xs text-slate-600">Polarity: {art.sentiment.polarity.toFixed(2)}</span>
                                                    </div>
                                                </li>
                                            )) || <li className="text-slate-600 text-sm">No external signals found.</li>}
                                        </ul>
                                    </div>
                                </div>
                            </div>
                        </motion.div>
                    </div>
                )}
            </main>
        </div>
    );
}
