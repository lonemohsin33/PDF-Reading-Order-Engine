import { useState } from "react"

import UploadPage from "./pages/UploadPage/UploadPage"
import DocumentPage from "./pages/DocumentPage/DocumentPage"

import "./App.css"


function App() {
  const [documentId, setDocumentId] = useState(null)

  const handleUploadComplete = (id) => {
    setDocumentId(id)
  }

  if (!documentId) {
    return (
      <UploadPage
        onUploadComplete={handleUploadComplete}
      />
    )
  }

  return (
    <DocumentPage
      documentId={documentId}
    />
  )
}

export default App