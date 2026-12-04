import "./ProgressBar.css"


function ProgressBar({ progress }) {
  return (
    <div className="progress-bar-container">

      <div className="progress-bar">

        <div
          className="progress-bar-fill"
          style={{
            width: `${progress}%`
          }}
        />

      </div>

      <span className="progress-percentage">
        {progress}%
      </span>

    </div>
  )
}

export default ProgressBar