import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Upload, X, Camera, FileText, AlertCircle, CheckCircle } from 'lucide-react';
import axios from 'axios';

const ComplaintForm = ({ onSuccess }) => {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    citizen_name: '',
    contact_number: '',
    address: '',
    ward: '',
    complaint_text: '',
    urgency: 'Medium'
  });
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);

  const urgencyLevels = ['Low', 'Medium', 'High', 'Critical'];

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    setError('');
  };

  const handleFileSelect = (file) => {
    if (file && file.type.startsWith('image/')) {
      setSelectedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(file);
      setError('');
    } else {
      setError('Please select a valid image file');
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    const file = e.dataTransfer.files[0];
    handleFileSelect(file);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const removeFile = () => {
    setSelectedFile(null);
    setPreview(null);
  };

  const validateForm = () => {
    if (!formData.citizen_name.trim()) {
      setError('Please enter your name');
      return false;
    }
    if (!formData.contact_number.trim()) {
      setError('Please enter your contact number');
      return false;
    }
    if (!formData.address.trim()) {
      setError('Please enter your address');
      return false;
    }
    if (!formData.ward.trim()) {
      setError('Please enter your ward number');
      return false;
    }
    if (!formData.complaint_text.trim()) {
      setError('Please describe your complaint');
      return false;
    }
    if (formData.complaint_text.length < 10) {
      setError('Please provide more details about your complaint (at least 10 characters)');
      return false;
    }
    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setLoading(true);
    setError('');

    try {
      const formDataToSend = new FormData();
      
      // Add form fields
      Object.keys(formData).forEach(key => {
        formDataToSend.append(key, formData[key]);
      });

      // Add image if selected
      if (selectedFile) {
        formDataToSend.append('image', selectedFile);
      }

      const response = await axios.post('/api/complaint/submit', formDataToSend, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      if (response.data) {
        setSuccess(true);
        setFormData({
          citizen_name: '',
          contact_number: '',
          address: '',
          ward: '',
          complaint_text: '',
          urgency: 'Medium'
        });
        setSelectedFile(null);
        setPreview(null);
        
        if (onSuccess) {
          onSuccess();
        }

        // Redirect to complaint detail after 3 seconds
        setTimeout(() => {
          navigate(`/complaint/${response.data.complaint_id}`);
        }, 3000);
      }
    } catch (err) {
      console.error('Error submitting complaint:', err);
      setError(
        err.response?.data?.detail || 
        'Failed to submit complaint. Please try again.'
      );
    } finally {
      setLoading(false);
    }
  };

  if (success) {
    return (
      <div className="max-w-2xl mx-auto">
        <div className="card animate-fade-in">
          <div className="card-body text-center py-12">
            <div className="flex justify-center mb-4">
              <CheckCircle className="h-16 w-16 text-green-500" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-4">
              Complaint Submitted Successfully!
            </h2>
            <p className="text-gray-600 mb-6">
              Your complaint has been registered and is being processed by our AI system.
              You will be redirected to your complaint details shortly.
            </p>
            <div className="animate-pulse">
              <p className="text-sm text-gray-500">
                Redirecting to complaint details...
              </p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="card">
        <div className="card-header">
          <h2 className="text-xl font-semibold text-gray-900 flex items-center">
            <FileText className="h-5 w-5 mr-2" />
            Submit New Complaint
          </h2>
          <p className="text-sm text-gray-600 mt-1">
            Fill in the details below and optionally upload an image of the issue
          </p>
        </div>

        <div className="card-body">
          {error && (
            <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-md flex items-center">
              <AlertCircle className="h-5 w-5 text-red-500 mr-2" />
              <span className="text-red-700 text-sm">{error}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Personal Information */}
            <div>
              <h3 className="text-lg font-medium text-gray-900 mb-4">Personal Information</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="form-group">
                  <label className="form-label">Full Name *</label>
                  <input
                    type="text"
                    name="citizen_name"
                    value={formData.citizen_name}
                    onChange={handleInputChange}
                    className="form-input"
                    placeholder="Enter your full name"
                    disabled={loading}
                  />
                </div>
                <div className="form-group">
                  <label className="form-label">Contact Number *</label>
                  <input
                    type="tel"
                    name="contact_number"
                    value={formData.contact_number}
                    onChange={handleInputChange}
                    className="form-input"
                    placeholder="Enter your phone number"
                    disabled={loading}
                  />
                </div>
              </div>
            </div>

            {/* Location Information */}
            <div>
              <h3 className="text-lg font-medium text-gray-900 mb-4">Location Details</h3>
              <div className="space-y-4">
                <div className="form-group">
                  <label className="form-label">Address *</label>
                  <input
                    type="text"
                    name="address"
                    value={formData.address}
                    onChange={handleInputChange}
                    className="form-input"
                    placeholder="Enter the complete address"
                    disabled={loading}
                  />
                </div>
                <div className="form-group">
                  <label className="form-label">Ward Number *</label>
                  <input
                    type="text"
                    name="ward"
                    value={formData.ward}
                    onChange={handleInputChange}
                    className="form-input"
                    placeholder="Enter ward number or name"
                    disabled={loading}
                  />
                </div>
              </div>
            </div>

            {/* Complaint Details */}
            <div>
              <h3 className="text-lg font-medium text-gray-900 mb-4">Complaint Details</h3>
              <div className="space-y-4">
                <div className="form-group">
                  <label className="form-label">Urgency Level</label>
                  <select
                    name="urgency"
                    value={formData.urgency}
                    onChange={handleInputChange}
                    className="form-select"
                    disabled={loading}
                  >
                    {urgencyLevels.map(level => (
                      <option key={level} value={level}>{level}</option>
                    ))}
                  </select>
                </div>
                <div className="form-group">
                  <label className="form-label">Complaint Description *</label>
                  <textarea
                    name="complaint_text"
                    value={formData.complaint_text}
                    onChange={handleInputChange}
                    className="form-textarea"
                    rows="4"
                    placeholder="Please describe your complaint in detail..."
                    disabled={loading}
                  />
                  <p className="text-xs text-gray-500 mt-1">
                    Minimum 10 characters. Be as specific as possible for better AI classification.
                  </p>
                </div>
              </div>
            </div>

            {/* Image Upload */}
            <div>
              <h3 className="text-lg font-medium text-gray-900 mb-4">
                <Camera className="h-5 w-5 mr-2 inline" />
                Upload Image (Optional)
              </h3>
              
              {!preview ? (
                <div
                  className="upload-area"
                  onDrop={handleDrop}
                  onDragOver={handleDragOver}
                  onClick={() => document.getElementById('file-input').click()}
                >
                  <Upload className="h-12 w-12 text-gray-400 mx-auto mb-3" />
                  <p className="text-gray-600 mb-2">
                    Drag and drop an image here, or click to select
                  </p>
                  <p className="text-sm text-gray-500">
                    Supports: JPG, PNG, GIF (Max 10MB)
                  </p>
                  <input
                    id="file-input"
                    type="file"
                    accept="image/*"
                    onChange={(e) => handleFileSelect(e.target.files[0])}
                    className="hidden"
                    disabled={loading}
                  />
                </div>
              ) : (
                <div className="relative">
                  <img
                    src={preview}
                    alt="Complaint preview"
                    className="w-full h-64 object-cover rounded-lg"
                  />
                  <button
                    type="button"
                    onClick={removeFile}
                    className="absolute top-2 right-2 bg-red-500 text-white p-2 rounded-full hover:bg-red-600 transition-colors"
                    disabled={loading}
                  >
                    <X className="h-4 w-4" />
                  </button>
                </div>
              )}
            </div>

            {/* Submit Button */}
            <div className="flex justify-end space-x-3">
              <button
                type="button"
                onClick={() => navigate('/dashboard')}
                className="btn-secondary"
                disabled={loading}
              >
                Cancel
              </button>
              <button
                type="submit"
                className="btn-primary flex items-center"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <div className="spinner h-4 w-4 mr-2"></div>
                    Processing...
                  </>
                ) : (
                  'Submit Complaint'
                )}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default ComplaintForm;
