<?php

namespace App\Actions;

class SnoozeReminder
{
    public function execute(int $reminderId, int $minutes): array
    {
        return [
            'reminder_id' => $reminderId,
            'snoozed_for_minutes' => $minutes,
            'status' => 'snoozed',
        ];
    }
}
