import React from 'react';

const Footer = () => {
  return (
    <footer className="bg-gray-800 text-white">
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* About Section */}
          <div>
            <h3 className="text-lg font-semibold mb-4">About the System</h3>
            <p className="text-gray-300 text-sm">
              Multimodal Civic Complaint Intelligence & Reporting System uses advanced AI 
              to automatically classify and route citizen complaints to the appropriate 
              municipal departments for faster resolution.
            </p>
          </div>

          {/* Features Section */}
          <div>
            <h3 className="text-lg font-semibold mb-4">Features</h3>
            <ul className="text-gray-300 text-sm space-y-2">
              <li>• AI-powered complaint classification</li>
              <li>• Image and text analysis</li>
              <li>• Real-time status tracking</li>
              <li>• Official PDF reports</li>
              <li>• Department auto-assignment</li>
            </ul>
          </div>

          {/* Contact Section */}
          <div>
            <h3 className="text-lg font-semibold mb-4">Contact</h3>
            <div className="text-gray-300 text-sm space-y-2">
              <p><strong>Municipal Corporation</strong></p>
              <p>Civic Services Department</p>
              <p>Helpline: 1800-XXX-XXXX</p>
              <p>Email: complaints@municipality.gov</p>
              <p className="mt-4 text-xs">
                © 2024 Municipal Corporation. All rights reserved.
              </p>
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="border-t border-gray-700 mt-8 pt-6">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <p className="text-gray-400 text-sm">
              Powered by Multimodal AI Technology
            </p>
            <div className="flex space-x-6 mt-4 md:mt-0">
              <a href="#" className="text-gray-400 hover:text-white text-sm transition-colors">
                Privacy Policy
              </a>
              <a href="#" className="text-gray-400 hover:text-white text-sm transition-colors">
                Terms of Service
              </a>
              <a href="#" className="text-gray-400 hover:text-white text-sm transition-colors">
                Help
              </a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
