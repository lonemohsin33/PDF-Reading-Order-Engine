import FileUploader from "../../components/FileUploader/FileUploader"

import "./UploadPage.css"


function UploadPage({ onUploadComplete }) {
  return (
    <div className="upload-page">

      <div className="upload-page-content">

        <h1>PDF Reading-Order Engine</h1>

        <FileUploader
          onUploadComplete={onUploadComplete}
        />

      </div>

    </div>
  )
}

export default UploadPage