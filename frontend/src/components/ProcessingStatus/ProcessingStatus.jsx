import ProgressBar from "../ProgressBar/ProgressBar"

import "./ProcessingStatus.css"


function ProcessingStatus({
  status,
  processedPages,
  totalPages,
  progress,
  availablePages,
}) {
  return (
    <div className="processing-status">

      <div className="processing-header">

        <span>
          {status === "completed"
            ? "Processing completed"
            : "Processing document"}
        </span>

        <span>
          {processedPages} / {totalPages} pages
        </span>

      </div>

      <ProgressBar
        progress={progress}
      />

      <div className="available-pages">
        <span>
          Available pages
        </span>

        <strong>
          {availablePages}
        </strong>
      </div>

    </div>
  )
}

export default ProcessingStatus