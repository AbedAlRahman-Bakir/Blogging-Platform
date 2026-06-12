document.addEventListener("DOMContentLoaded", function () {
  const editButton = document.querySelector(".edit-btn");
  const editTitle = document.getElementById("edit-title");
  const editTag = document.getElementById("edit-tag");
  const editCategory = document.getElementById("edit-category");
  const editContent = document.getElementById("edit-content");
  const updateForm = document.querySelector("#editPostForm");

  let currentId = null;

  //fill modal with existing post data
  editButton.addEventListener("click", function(){
        currentId = editButton.dataset.id;
        editTitle.value = editButton.dataset.title;
        editTag.value = editButton.dataset.tag;
        editCategory.value = editButton.dataset.category;
        editContent.value = editButton.dataset.content;
    })
  
  // Handle form submit (update post)
  updateForm.addEventListener("submit", function (e){
    e.preventDefault();

    // handle tags input
    const tags = editTag.value
      .split(",")
      .map((tag) => tag.trim())
      .filter((tag) => tag.length > 0);
    // Collect updated values
    const updatedData = {
      title: editTitle.value,
      tags: tags,
      category: editCategory.value,
      content: editContent.value,
    };
    // Send PUT request to update the post
    fetch(`/posts/update_post/${currentId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(updatedData),
    }).then((response) => {
      if (!response.ok) {
        return response.json().then((data) => {
          if (data.errors) {
            let errorMessages = Object.values(data.errors).join("\n");
            alert("Error updating post:\n" + errorMessages);
          } else if (data.error) {
            alert("Error: " + data.error);
          }
        });
      }
      const res = response.json();
      document.location.reload();
      return res;
    });
  })
});
