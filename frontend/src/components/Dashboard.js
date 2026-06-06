import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { 
  FileText, 
  TrendingUp, 
  Clock, 
  CheckCircle, 
  AlertTriangle,
  BarChart3,
  Users,
  Activity
} from 'lucide-react';
import axios from 'axios';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await axios.get('/api/stats');
      setStats(response.data);
    } catch (err) {
      console.error('Error fetching stats:', err);
      setError('Failed to load statistics');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="spinner"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-12">
        <AlertTriangle className="h-12 w-12 text-red-500 mx-auto mb-4" />
        <p className="text-red-600">{error}</p>
      </div>
    );
  }

  const StatCard = ({ title, value, icon: Icon, color, change }) => (
    <div className="card hover:shadow-lg transition-shadow duration-200">
      <div className="card-body">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm font-medium text-gray-600">{title}</p>
            <p className="text-2xl font-bold text-gray-900">{value}</p>
            {change && (
              <p className={`text-sm ${change >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                {change >= 0 ? '+' : ''}{change}%
              </p>
            )}
          </div>
          <div className={`p-3 rounded-full ${color}`}>
            <Icon className="h-6 w-6 text-white" />
          </div>
        </div>
      </div>
    </div>
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-2">
          Overview of civic complaint management system
        </p>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Link
          to="/submit"
          className="card hover:shadow-lg transition-all duration-200 hover:scale-105 group"
        >
          <div className="card-body text-center">
            <FileText className="h-8 w-8 text-blue-600 mx-auto mb-2 group-hover:scale-110 transition-transform" />
            <h3 className="font-semibold text-gray-900">Submit Complaint</h3>
            <p className="text-sm text-gray-600">File a new complaint</p>
          </div>
        </Link>

        <Link
          to="/complaints"
          className="card hover:shadow-lg transition-all duration-200 hover:scale-105 group"
        >
          <div className="card-body text-center">
            <Activity className="h-8 w-8 text-green-600 mx-auto mb-2 group-hover:scale-110 transition-transform" />
            <h3 className="font-semibold text-gray-900">View All</h3>
            <p className="text-sm text-gray-600">Browse complaints</p>
          </div>
        </Link>

        <div className="card hover:shadow-lg transition-all duration-200 group">
          <div className="card-body text-center">
            <BarChart3 className="h-8 w-8 text-purple-600 mx-auto mb-2 group-hover:scale-110 transition-transform" />
            <h3 className="font-semibold text-gray-900">Analytics</h3>
            <p className="text-sm text-gray-600">View reports</p>
          </div>
        </div>

        <div className="card hover:shadow-lg transition-all duration-200 group">
          <div className="card-body text-center">
            <Users className="h-8 w-8 text-orange-600 mx-auto mb-2 group-hover:scale-110 transition-transform" />
            <h3 className="font-semibold text-gray-900">Citizens</h3>
            <p className="text-sm text-gray-600">User management</p>
          </div>
        </div>
      </div>

      {/* Statistics */}
      {stats && (
        <>
          {/* Main Stats */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            <StatCard
              title="Total Complaints"
              value={stats.total_complaints || 0}
              icon={FileText}
              color="bg-blue-500"
            />
            <StatCard
              title="Pending"
              value={stats.pending_complaints || 0}
              icon={Clock}
              color="bg-yellow-500"
            />
            <StatCard
              title="Completed"
              value={stats.completed_complaints || 0}
              icon={CheckCircle}
              color="bg-green-500"
            />
            <StatCard
              title="Completion Rate"
              value={`${stats.completion_rate?.toFixed(1) || 0}%`}
              icon={TrendingUp}
              color="bg-purple-500"
            />
          </div>

          {/* Category Distribution */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="card">
              <div className="card-header">
                <h3 className="text-lg font-semibold text-gray-900">
                  Category Distribution
                </h3>
              </div>
              <div className="card-body">
                <div className="space-y-3">
                  {Object.entries(stats.category_distribution || {}).map(([category, count]) => (
                    <div key={category} className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                        <span className="text-sm font-medium text-gray-900 capitalize">
                          {category.replace('_', ' ')}
                        </span>
                      </div>
                      <span className="text-sm text-gray-600">{count}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Department Distribution */}
            <div className="card">
              <div className="card-header">
                <h3 className="text-lg font-semibold text-gray-900">
                  Department Distribution
                </h3>
              </div>
              <div className="card-body">
                <div className="space-y-3">
                  {Object.entries(stats.department_distribution || {}).map(([department, count]) => (
                    <div key={department} className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                        <span className="text-sm font-medium text-gray-900">
                          {department.split(' ')[0]}...
                        </span>
                      </div>
                      <span className="text-sm text-gray-600">{count}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </>
      )}

      {/* Recent Activity */}
      <div className="card">
        <div className="card-header">
          <h3 className="text-lg font-semibold text-gray-900">System Information</h3>
        </div>
        <div className="card-body">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="text-center p-4 bg-blue-50 rounded-lg">
              <BarChart3 className="h-8 w-8 text-blue-600 mx-auto mb-2" />
              <h4 className="font-semibold text-gray-900">AI Powered</h4>
              <p className="text-sm text-gray-600">Multimodal classification</p>
            </div>
            <div className="text-center p-4 bg-green-50 rounded-lg">
              <CheckCircle className="h-8 w-8 text-green-600 mx-auto mb-2" />
              <h4 className="font-semibold text-gray-900">Fast Processing</h4>
              <p className="text-sm text-gray-600">Real-time analysis</p>
            </div>
            <div className="text-center p-4 bg-purple-50 rounded-lg">
              <FileText className="h-8 w-8 text-purple-600 mx-auto mb-2" />
              <h4 className="font-semibold text-gray-900">PDF Reports</h4>
              <p className="text-sm text-gray-600">Official documentation</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
