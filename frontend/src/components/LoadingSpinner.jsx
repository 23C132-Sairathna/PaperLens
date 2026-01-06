import React from 'react';

export default function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center justify-center py-12 gap-4">
      <div className="relative w-16 h-16">
        <div className="absolute inset-0 rounded-full border-4 border-gray-200"></div>
        <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-blue-500 animate-spin"></div>
      </div>
      <div className="text-center">
        <p className="text-gray-700 font-semibold">Analyzing your paper...</p>
        <p className="text-gray-500 text-sm mt-2">This may take a minute or two</p>
      </div>
    </div>
  );
}
