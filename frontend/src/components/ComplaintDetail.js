import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  ArrowLeft,
  Download,
  CheckCircle,
  Clock,
  MapPin,
  User,
  Phone,
  Calendar,
  FileText,
  AlertTriangle,
  Brain,
  BarChart3
} from 'lucide-react';
import axios from 'axios';

const ComplaintDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [complaint, setComplaint] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [updatingStatus, setUpdatingStatus] = useState(false);

  useEffect(() => {
    fetchComplaint();
  }, [id]);

  const fetchComplaint = async () => {
    try {
      const response = await axios.get(`/api/complaint/${id}`);
      setComplaint(response.data);
    } catch (err) {
      console.error('Error fetching complaint:', err);
      setError('Complaint not found');
    } finally {
      setLoading(false);
    }
  };

  const updateStatus = async (newStatus) => {
    setUpdatingStatus(true);
    try {
      await axios.put(`/api/complaint/${id}/status`, { status: newStatus });
      setComplaint(prev => ({ ...prev, status: newStatus }));
    } catch (err) {
      console.error('Error updating status:', err);
      setError('Failed to update status');
    } finally {
      setUpdatingStatus(false);
    }
  };

  const downloadPDF = async () => {
    try {
      const response = await axios.get(`/api/complaint/${id}/pdf`, {
        responseType: 'blob'
      });
      
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `${id}_report.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      console.error('Error downloading PDF:', err);
      setError('Failed to download PDF report');
    }
  };

  const formatDate = (timestamp) => {
    try {
      const date = new Date(timestamp);
      return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    } catch {
      return timestamp;
    }
  };

  const getStatusBadge = (status) => {
    return status === 'Completed' ? (
      <span className="status-completed">
        <CheckCircle className="h-4 w-4 mr-2" />
        Completed
      </span>
    ) : (
      <span className="status-pending">
        <Clock className="h-4 w-4 mr-2" />
        Pending
      </span>
    );
  };

  const getUrgencyBadge = (urgency) => {
    const urgencyClass = `urgency-${urgency.toLowerCase()}`;
    return <span className={urgencyClass}>{urgency}</span>;
  };

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'text-green-600';
    if (confidence >= 0.6) return 'text-yellow-600';
    return 'text-red-600';
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="spinner"></div>
      </div>
    );
  }

  if (error || !complaint) {
    return (
      <div className="text-center py-12">
        <AlertTriangle className="h-12 w-12 text-red-500 mx-auto mb-4" />
        <h2 className="text-xl font-semibold text-gray-900 mb-2">Complaint Not Found</h2>
        <p className="text-gray-600 mb-4">{error || 'The complaint you are looking for does not exist.'}</p>
        <button
          onClick={() => navigate('/complaints')}
          className="btn-primary"
        >
          Back to Complaints
        </button>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <button
            onClick={() => navigate('/complaints')}
            className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <ArrowLeft className="h-5 w-5" />
          </button>
          <div>
            <h1 className="text-2xl font-bold text-gray-900">Complaint Details</h1>
            <p className="text-gray-600">ID: {complaint.complaint_id}</p>
          </div>
        </div>
        <div className="flex space-x-3">
          <button
            onClick={downloadPDF}
            className="btn-secondary flex items-center"
          >
            <Download className="h-4 w-4 mr-2" />
            Download PDF
          </button>
          {complaint.status === 'Pending' && (
            <button
              onClick={() => updateStatus('Completed')}
              disabled={updatingStatus}
              className="btn-success flex items-center"
            >
              {updatingStatus ? (
                <>
                  <div className="spinner h-4 w-4 mr-2"></div>
                  Updating...
                </>
              ) : (
                <>
                  <CheckCircle className="h-4 w-4 mr-2" />
                  Mark as Completed
                </>
              )}
            </button>
          )}
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-md p-4">
          <p className="text-red-700">{error}</p>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Main Content */}
        <div className="lg:col-span-2 space-y-6">
          {/* Complaint Information */}
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                <FileText className="h-5 w-5 mr-2" />
                Complaint Information
              </h3>
            </div>
            <div className="card-body space-y-4">
              <div>
                <h4 className="font-medium text-gray-900 mb-2">Description</h4>
                <p className="text-gray-700 bg-gray-50 p-4 rounded-lg">
                  {complaint.complaint_text}
                </p>
              </div>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Status</h4>
                  {getStatusBadge(complaint.status)}
                </div>
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Urgency</h4>
                  {getUrgencyBadge(complaint.urgency)}
                </div>
              </div>

              {complaint.image_path && (
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Attached Image</h4>
                  <img
                    src={complaint.image_path}
                    alt="Complaint image"
                    className="w-full h-64 object-cover rounded-lg"
                    onError={(e) => {
                      e.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="400" height="300"%3E%3Crect width="400" height="300" fill="%23f3f4f6"/%3E%3Ctext x="50%25" y="50%25" dominant-baseline="middle" text-anchor="middle" font-family="Arial" font-size="16" fill="%236b7280"%3EImage not available%3C/text%3E%3C/svg%3E';
                    }}
                  />
                </div>
              )}
            </div>
          </div>

          {/* AI Classification Results */}
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                <Brain className="h-5 w-5 mr-2" />
                AI Classification Results
              </h3>
            </div>
            <div className="card-body space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Predicted Category</h4>
                  <p className="text-lg font-semibold text-blue-600 capitalize">
                    {complaint.category.replace('_', ' ')}
                  </p>
                </div>
                <div>
                  <h4 className="font-medium text-gray-900 mb-2">Confidence Level</h4>
                  <p className={`text-lg font-semibold ${getConfidenceColor(complaint.confidence)}`}>
                    {(complaint.confidence * 100).toFixed(1)}%
                  </p>
                </div>
              </div>

              <div>
                <h4 className="font-medium text-gray-900 mb-2">Assigned Department</h4>
                <p className="text-gray-700 bg-blue-50 p-3 rounded-lg">
                  {complaint.department}
                </p>
              </div>

              {complaint.all_probabilities && (
                <div>
                  <h4 className="font-medium text-gray-900 mb-2 flex items-center">
                    <BarChart3 className="h-4 w-4 mr-2" />
                    Probability Distribution
                  </h4>
                  <div className="space-y-2">
                    {Object.entries(complaint.all_probabilities).map(([category, prob]) => (
                      <div key={category} className="flex items-center justify-between">
                        <span className="text-sm font-medium text-gray-700 capitalize">
                          {category.replace('_', ' ')}
                        </span>
                        <div className="flex items-center space-x-2">
                          <div className="w-32 bg-gray-200 rounded-full h-2">
                            <div
                              className="bg-blue-600 h-2 rounded-full"
                              style={{ width: `${prob * 100}%` }}
                            ></div>
                          </div>
                          <span className="text-sm text-gray-600 w-12 text-right">
                            {(prob * 100).toFixed(1)}%
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Sidebar */}
        <div className="space-y-6">
          {/* Citizen Information */}
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                <User className="h-5 w-5 mr-2" />
                Citizen Information
              </h3>
            </div>
            <div className="card-body space-y-3">
              <div>
                <h4 className="font-medium text-gray-900 mb-1">Name</h4>
                <p className="text-gray-700">{complaint.citizen_name}</p>
              </div>
              <div>
                <h4 className="font-medium text-gray-900 mb-1">Contact</h4>
                <p className="text-gray-700 flex items-center">
                  <Phone className="h-4 w-4 mr-2" />
                  {complaint.contact_number}
                </p>
              </div>
            </div>
          </div>

          {/* Location Information */}
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                <MapPin className="h-5 w-5 mr-2" />
                Location
              </h3>
            </div>
            <div className="card-body space-y-3">
              <div>
                <h4 className="font-medium text-gray-900 mb-1">Address</h4>
                <p className="text-gray-700">{complaint.address}</p>
              </div>
              <div>
                <h4 className="font-medium text-gray-900 mb-1">Ward</h4>
                <p className="text-gray-700">{complaint.ward}</p>
              </div>
            </div>
          </div>

          {/* Timeline */}
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                <Calendar className="h-5 w-5 mr-2" />
                Timeline
              </h3>
            </div>
            <div className="card-body space-y-3">
              <div>
                <h4 className="font-medium text-gray-900 mb-1">Submitted</h4>
                <p className="text-gray-700">{formatDate(complaint.timestamp)}</p>
              </div>
              {complaint.updated_timestamp && (
                <div>
                  <h4 className="font-medium text-gray-900 mb-1">Last Updated</h4>
                  <p className="text-gray-700">{formatDate(complaint.updated_timestamp)}</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ComplaintDetail;
