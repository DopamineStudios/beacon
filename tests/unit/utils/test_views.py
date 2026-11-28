"""Unit tests for Beacon utility views (ConfirmationView, DestructiveConfirmationView, etc.)."""

import asyncio
from functools import partial
from unittest.mock import AsyncMock, MagicMock

import discord
import pytest

from beacon.utils.views import ConfirmationView, DestructiveConfirmationView, PrivateView


@pytest.mark.asyncio
async def test_private_view_interaction_check():
    """Test PrivateView interaction check rejects unauthorized users."""
    mock_user = MagicMock(spec=discord.User)
    mock_user.id = 123
    mock_user.mention = "<@123>"

    other_user = MagicMock(spec=discord.User)
    other_user.id = 456

    view = PrivateView(user=mock_user)

    interaction = MagicMock(spec=discord.Interaction)
    interaction.user = other_user
    interaction.client = MagicMock()
    interaction.response = MagicMock()
    interaction.response.send_message = AsyncMock()

    result = await view.interaction_check(interaction)
    assert result is False
    interaction.response.send_message.assert_awaited_once()


@pytest.mark.asyncio
async def test_confirmation_view_lifecycle_and_parent_refresh():
    """Test ConfirmationView confirmation, cancellation, timeout, and parent refresh callbacks."""
    mock_user = MagicMock(spec=discord.User)
    mock_user.id = 123

    interaction = MagicMock(spec=discord.Interaction)
    interaction.user = mock_user
    interaction.response = MagicMock()
    interaction.response.is_done.return_value = False
    interaction.response.edit_message = AsyncMock()
    interaction.message = MagicMock(spec=discord.Message)
    interaction.message.edit = AsyncMock()

    refresh_called = []

    async def async_refresh():
        refresh_called.append("async")

    parent_view = MagicMock(spec=discord.ui.View)
    view = ConfirmationView(
        user=mock_user,
        parent_view=parent_view,
        parent_view_rebuild_function=async_refresh
    )

    # Test confirmation callback
    await view.confirm_callback(interaction)
    assert view.value is True
    assert view.title_text == "Action Confirmed"

    # Wait for the 1.5-second delayed execution mechanism
    await asyncio.sleep(1.6)
    assert "async" in refresh_called


@pytest.mark.asyncio
async def test_destructive_confirmation_view_cancel_and_sync_refresh():
    """Test DestructiveConfirmationView cancel callback and synchronous parent refresh function."""
    mock_user = MagicMock(spec=discord.User)
    mock_user.id = 123

    interaction = MagicMock(spec=discord.Interaction)
    interaction.user = mock_user
    interaction.response = MagicMock()
    interaction.response.is_done.return_value = True
    interaction.response.edit_original_response = AsyncMock()
    interaction.message = MagicMock(spec=discord.Message)
    interaction.message.edit = AsyncMock()

    refresh_called = []

    def sync_refresh(val: str):
        refresh_called.append(val)

    partial_refresh = partial(sync_refresh, "sync_val")

    parent_view = MagicMock(spec=discord.ui.View)
    view = DestructiveConfirmationView(
        user=mock_user,
        parent_view=parent_view,
        parent_view_rebuild_function=partial_refresh
    )

    # Test cancel callback
    await view.cancel_callback(interaction)
    assert view.value is False
    assert view.title_text == "Action Cancelled"

    await asyncio.sleep(1.6)
    assert "sync_val" in refresh_called


@pytest.mark.asyncio
async def test_confirmation_view_timeout_refresh():
    """Test ConfirmationView timeout triggers parent update."""
    mock_user = MagicMock(spec=discord.User)
    mock_user.id = 123

    refresh_called = []

    def refresh():
        refresh_called.append("timeout")

    parent_view = MagicMock(spec=discord.ui.View)
    view = ConfirmationView(
        user=mock_user,
        parent_view=parent_view,
        parent_view_rebuild_function=refresh
    )
    view.message = MagicMock(spec=discord.Message)
    view.message.edit = AsyncMock()

    assert view.value is None
    await view.on_timeout()
    assert view.value is False
    assert view.title_text == "Timed Out"

    await asyncio.sleep(1.6)
    assert "timeout" in refresh_called
