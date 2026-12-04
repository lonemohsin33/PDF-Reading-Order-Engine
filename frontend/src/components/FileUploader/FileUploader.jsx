import { useState } from "react"

import { uploadDocument } from "../../api/documents"

import "./FileUploader.css"


function FileUploader({ onUploadComplete }) {
  const [file, setFile] = useState(null)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState(null)


  const handleFileChange = (event) => {
    const selectedFile = event.target.files[0]

    if (!selectedFile) {
      return
    }

    setFile(selectedFile)
    setError(null)
  }


  const handleUpload = async () => {
    if (!file) {
      return
    }

    try {
      setUploading(true)
      setError(null)

      const result = await uploadDocument(
        file,
        1
      )

      onUploadComplete(
        result.document_id
      )

    } catch (error) {
      console.error(error)

      setError(error.message)

    } finally {
      setUploading(false)
    }
  }


  return (
    <div className="file-uploader">

      <h2>Upload a PDF</h2>

      <input
        type="file"
        accept=".pdf"
        onChange={handleFileChange}
        disabled={uploading}
      />

      {file && (
        <p className="selected-file">
          Selected:{" "}
          <strong>
            {file.name}
          </strong>
        </p>
      )}

      <button
        onClick={handleUpload}
        disabled={!file || uploading}
      >
        {uploading
          ? "Uploading..."
          : "Upload"}
      </button>

      {error && (
        <p className="upload-error">
          {error}
        </p>
      )}

    </div>
  )
}

export default FileUploader