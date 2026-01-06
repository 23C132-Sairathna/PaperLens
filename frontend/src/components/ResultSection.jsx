import React from 'react';
import { FiChevronDown, FiChevronUp, FiBookOpen, FiTarget, FiTrendingUp, FiCheckCircle, FiAlertCircle, FiList } from 'react-icons/fi';

const sectionIcons = {
  abstract: FiBookOpen,
  problem_statement: FiTarget,
  methodology: FiList,
  results_findings: FiTrendingUp,
  key_contributions: FiCheckCircle,
  limitations: FiAlertCircle,
  references: FiList,
};

export default function ResultSection({ title, content, isExpanded, onToggle }) {
  if (!content) return null;

  const isArray = Array.isArray(content);
  const displayContent = isArray ? content.filter(item => item && item.trim()) : content;
  if (!displayContent || (isArray && displayContent.length === 0)) return null;

  // Section key and type
  const sectionKey = title.toLowerCase().replace(/\s+/g, '_').replace(/[&]/g, '');
  const isReferences = sectionKey.includes('reference');
  // No emoji, just a subtle icon for visual anchor
  const IconComponent = sectionIcons[sectionKey] || FiList;

  // Format section title (no emoji)
  const formatTitle = (t) => {
    return t
      .replace(/_/g, ' ')
      .replace(/&/g, '&')
      .split(' ')
      .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
      .join(' ');
  };

  return (
    <div className="border border-gray-200 rounded-lg overflow-hidden hover:shadow-lg transition-shadow duration-200">
      <button
        onClick={onToggle}
        className="w-full flex items-center justify-between bg-gradient-to-r from-slate-50 via-blue-50 to-blue-100 p-5 hover:from-slate-100 hover:via-blue-100 hover:to-blue-200 transition-colors duration-200 border-l-4 border-blue-500"
        aria-expanded={isExpanded}
      >
        <div className="flex items-center gap-3">
          <IconComponent className="w-5 h-5 text-blue-500 flex-shrink-0" />
          <h3 className="font-semibold text-gray-900 text-lg tracking-tight">{formatTitle(title)}</h3>
        </div>
        {isExpanded ? (
          <FiChevronUp className="w-5 h-5 text-blue-500 flex-shrink-0" />
        ) : (
          <FiChevronDown className="w-5 h-5 text-blue-500 flex-shrink-0" />
        )}
      </button>

      {isExpanded && (
        <div className="p-6 bg-white">
          {isArray ? (
            isReferences ? (
              <ol className="list-decimal list-inside space-y-2 pl-4 text-gray-800 text-base">
                {displayContent.map((item, index) => (
                  <li key={index} className="pl-1 mb-1">
                    <span className="">{item}</span>
                  </li>
                ))}
              </ol>
            ) : (
              <ul className="list-disc list-inside space-y-2 pl-4 text-gray-800 text-base">
                {displayContent.map((item, index) => (
                  <li key={index} className="pl-1 mb-1">
                    <span>{item}</span>
                  </li>
                ))}
              </ul>
            )
          ) : (
            <div className="prose prose-sm max-w-none">
              <p className="text-gray-800 leading-relaxed whitespace-pre-wrap text-base">
                {displayContent}
              </p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
