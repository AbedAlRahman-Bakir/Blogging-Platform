
// JavaScript for client-side validation and interactivity

(() => {
  "use strict";

  const forms = document.querySelectorAll(".needs-validation");

  Array.from(forms).forEach((form) => {
    form.addEventListener(
      "submit",
      (event) => {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
        }

        form.classList.add("was-validated");
      },
      false
    );
  });
})();

// Handle Edit Post Modal

document.addEventListener("DOMContentLoaded", function () {
  const editButtons = document.querySelectorAll(".edit-btn");
  const editTitle = document.getElementById("edit-title");
  const editTag = document.getElementById("edit-tag");
  const editCategory = document.getElementById("edit-category");
  const editContent = document.getElementById("edit-content");
  const editForm = document.getElementById("editPostForm");

  let currentId = null;

  editButtons.forEach((button) => {
    button.addEventListener("click", () => {
      currentId = button.dataset.id;
      editTitle.value = button.dataset.title;
      editTag.value = button.dataset.tag;
      editCategory.value = button.dataset.category;
      editContent.value = button.dataset.content;
    });
  });

  // Handle form submit (update post)
  editForm.addEventListener("submit", function (e) {
    e.preventDefault();

    // handle tags input
    const tags = editTag.value
      .split(",")
      .map((tag) => tag.trim())
      .filter((tag) => tag.length > 0);
    console.log("Processed tags:", tags);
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
  });
});

// Handle Add Post Modal
document.getElementById("newPostModal").addEventListener("submit", function () {
  const title = document.getElementById("new-title").value;
  const tags = document.getElementById("new-tag").value;
  const category = document.getElementById("new-category").value;
  const content = document.getElementById("new-content").value;

  // handle tags input
  const tagList = tags
    .split(",")
    .map((tag) => tag.trim())
    .filter((tag) => tag.length > 0);

  const createData = {
    title: title,
    tags: tagList,
    category: category,
    content: content,
  };

  fetch("/posts/create_post", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(createData),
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
    return res;
  });
});

// Handle Delete Post
document.querySelectorAll(".fa-trash").forEach((icon) => {
  icon.addEventListener("click", () => {
    const postId = icon.dataset.id;
    if (confirm("Are you sure you want to delete this post?")) {
      fetch(`/posts/delete_post/${postId}`, {
        method: "DELETE",
      }).then((response) => {
        if (response.ok) {
          document.location.reload();
        } else {
          return response.json().then((data) => {
            if (data.error) {
              alert(data.error, "danger");
            } else {
              alert("Error deleting post", "danger");
            }
          });
        }
      });
    }
  });
});

// Handle Card Click to View Post
document.querySelectorAll(".card").forEach((card) => {
  card.addEventListener("click", (e) => {
    if (!e.target.classList.contains("fa-trash") && !e.target.classList.contains("fa-pen-to-square")) {
      const postId = card.dataset.id;
      window.location.href = `/posts/view_post/${postId}`;
    }
  })
})

// Handle Search input 
document.querySelector(".fa-magnifying-glass").addEventListener("click", () => {
  const term = document.querySelector(".search-input").value;
  if (term.trim() !== ""){
    window.location.href = `/posts/search?term=${encodeURIComponent(term)}`;
  }
  else{
    window.location.href = `/dashboard`;
  }
})