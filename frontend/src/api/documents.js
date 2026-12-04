const API_BASE_URL = "http://localhost:5000"


export async function uploadDocument(file, userId) {
  const formData = new FormData()

  formData.append("file", file)
  formData.append("user_id", userId)

  const response = await fetch(
    `${API_BASE_URL}/documents/upload`,
    {
      method: "POST",
      body: formData,
    }
  )

  if (!response.ok) {
    const error = await response.json().catch(() => ({}))

    throw new Error(
      error.err || "Failed to upload document"
    )
  }

  return response.json()
}


export async function getDocumentProgress(documentId) {
  const response = await fetch(
    `${API_BASE_URL}/documents/${documentId}/progress`
  )

  if (!response.ok) {
    throw new Error("Failed to get document progress")
  }

  return response.json()
}


export async function getDocumentPages(documentId) {
  const response = await fetch(
    `${API_BASE_URL}/documents/${documentId}/pages`
  )

  if (!response.ok) {
    throw new Error("Failed to get document pages")
  }

  return response.json()
}


export async function getDocumentPage(
  documentId,
  pageNumber
) {
  const response = await fetch(
    `${API_BASE_URL}/documents/${documentId}/pages/${pageNumber}`
  )

  if (!response.ok) {
    throw new Error("Failed to get document page")
  }

  return response.json()
}